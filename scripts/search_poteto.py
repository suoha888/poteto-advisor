# -*- coding: utf-8 -*-
"""
Deterministic local FTS5 BM25 retrieval CLI for the `poteto-advisor` skill.
Queries the denoised, JEV-classified canonical 4-source corpus (tweets, X articles,
deduplicated primary talks, and pstack docs/skills) in <50ms with zero external deps.

Usage examples:
  python search_poteto.py "useEffect comments lint" --limit 8
  python search_poteto.py "verification meat proxy" --source talk --limit 5
  python search_poteto.py "in-your-own-words" --source pstack
  python search_poteto.py --pillar P2_ENV_CONSTRAINTS --use-case CODE_REVIEW --top-tweets 15
  python search_poteto.py --id "pstack_skill:interrogate"
  python search_poteto.py --verify-id "tweet:2102050467505430555"

Anchors are accepted exactly as they are written in `references/*.md`, including
talk shorthands and timestamps, e.g.
  python search_poteto.py --verify-id "talk:all-code-is-slop@05:26"
  python search_poteto.py --verify-id "talk:latent-space@00:30:41"
  python search_poteto.py --id "talk:2026-12-10_just_one_more_software_factory@00:46:34"
"""

import argparse
import json
import pathlib
import re
import sqlite3
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

_SKILL_ROOT = pathlib.Path(__file__).resolve().parent.parent
CORPUS_ROOT = _SKILL_ROOT / "research_corpus"
FTS_DB_PATH = CORPUS_ROOT / "distilled_corpus" / "poteto_fts.sqlite"

FTS5_RESERVED = {"AND", "OR", "NOT", "NEAR"}
VALID_TS_RE = re.compile(r"^\d{1,3}:\d{2}(?::\d{2})?$")

# Documented shorthand anchors -> canonical indexed talk slug.
# Keep in sync with the mapping table in `references/mental-models.md`.
TALK_ALIASES = {
    "latent-space": "2026-12-04_latent_space_grokbot_1_0",
    "grok-bot-qa": "2026-11-20_matt_palmer_qa",
    "all-code-is-slop": "2026-11-11_aie_all_code_is_slop",
    "rise-of-ai-coworkers": "2026-11-14_yc_lightcone",
    "matt-pocock-live": "2026-10-02_matt_pocock_qa",
    "14-best-bots": "2026-09-27_peter_yang_14_bots",
    "team-of-ai-agents": "2026-09-26_perfology_team_of_ai_agents",
    "lauren-tan-xai-grokbot": "2026-08-25_xai_grokbot_talk",
    "replace-swe": "2026-08-13_mts_agents_replace_swe",
    # historical slug spellings that appear in references/*.md
    "2026-11-11_aie_code_all_code_is_slop": "2026-11-11_aie_all_code_is_slop",
    "2026-10-02_matt_pocock_live_interview": "2026-10-02_matt_pocock_qa",
    "2026-12-04_latent_space_why_bots": "2026-12-04_latent_space_grokbot_1_0",
    "2026-11-20_matt_palmer_grok_bot_qa": "2026-11-20_matt_palmer_qa",
}


def sanitize_fts_query(raw: str) -> str:
    """Turn free-form user/agent keywords into a safe FTS5 OR/AND query."""
    tokens = re.findall(r"[A-Za-z0-9_+#.-]+|[\u4e00-\u9fff]+", raw)
    cleaned = []
    for tok in tokens:
        t = tok.strip(".-")
        if len(t) >= 2:
            # Quote FTS5 reserved operators and tokens containing special chars like +, -, .
            if t.upper() in FTS5_RESERVED or re.search(r"[^A-Za-z0-9_\u4e00-\u9fff]", t):
                cleaned.append(f'"{t}"')
            else:
                cleaned.append(t)
    if not cleaned:
        return '""'
    # Prefer OR for multi-term bilingual recall; BM25 ranks multi-term matches highest automatically
    return " OR ".join(cleaned[:14])


def timestamp_forms(ts: str) -> set:
    """Every textual form a transcript may use for the same instant.

    Transcripts in this corpus mix `M:SS`, `MM:SS` and `[HH:MM:SS]`, and the same
    moment is cited in references with either convention.
    """
    parts = [int(x) for x in ts.split(":")]
    forms = {ts}
    if len(parts) == 3:
        h, m, s = parts
        forms |= {
            f"{h}:{m:02d}:{s:02d}",
            f"{h * 60 + m}:{s:02d}",
            f"{m}:{s:02d}",
            f"{m:02d}:{s:02d}",
        }
    elif len(parts) == 2:
        m, s = parts
        forms |= {
            f"{m}:{s:02d}",
            f"{m:02d}:{s:02d}",
            f"00:{m:02d}:{s:02d}",
            f"{m // 60}:{m % 60:02d}:{s:02d}",
        }
    return forms


def _timestamp_regex(form: str) -> re.Pattern:
    """Timestamp at the start of a line, optionally bracketed."""
    return re.compile(r"(?m)^\s*\[?" + re.escape(form) + r"\]?(?!\d)")


TS_IN_TEXT_RE = re.compile(r"(?m)^\s*\[?(\d{1,2}:\d{2}(?::\d{2})?)\]?(?!\d)")


def to_seconds(ts: str) -> int:
    parts = [int(x) for x in ts.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def talk_paragraphs(cur, doc_ids):
    """Paragraph-start timestamps of a talk as (seconds, form, doc_id), sorted."""
    out = []
    for doc_id in doc_ids:
        row = cur.execute("SELECT content FROM docs WHERE doc_id = ?", (doc_id,)).fetchone()
        if not row:
            continue
        for found in TS_IN_TEXT_RE.findall(row[0]):
            out.append((to_seconds(found), found, doc_id))
    return sorted(out)


def apply_talk_span(cur, res: dict) -> dict:
    """Resolve a cited talk timestamp to the paragraph that contains it.

    Transcripts mark paragraph *starts*, so a citation like `07:25` is correct when
    the paragraph starting at `7:19` is still running — not only on an exact marker.
    """
    ts = res.get("ts")
    if not ts or not res.get("doc_ids"):
        return res
    paras = talk_paragraphs(cur, res["doc_ids"])
    if not paras:
        return res
    target = to_seconds(ts)
    exact = [p for p in paras if p[1] in timestamp_forms(ts)]
    if exact:
        res["ts_ok"] = True
        res["doc_ids"] = [exact[0][2]]
        res["span_start"] = exact[0][1]
        res["note"] = None
        return res
    if target < paras[0][0]:
        res["ts_ok"] = False
        res["note"] = f"timestamp {ts} is before the first paragraph ({paras[0][1]})"
        return res
    start = [p for p in paras if p[0] <= target][-1]
    res["ts_ok"] = True
    res["doc_ids"] = [start[2]]
    res["span_start"] = start[1]
    res["note"] = f"falls inside the paragraph starting at {start[1]}"
    return res


def parse_anchor(anchor: str) -> dict:
    """Split a documented anchor into kind / base / chunk / timestamp."""
    raw = anchor.strip().strip("[]")
    ts = None
    if "@" in raw:
        raw, ts = raw.rsplit("@", 1)
        ts = ts.strip()
    chunk = None
    if "#" in raw:
        raw, chunk = raw.rsplit("#", 1)
        chunk = chunk.strip()
    kind = None
    base = raw
    for prefix in ("tweet", "article", "talk", "pstack_skill", "pstack_doc", "pstack"):
        if raw.startswith(prefix + ":"):
            kind = prefix
            base = raw[len(prefix) + 1:]
            break
    if kind is None:
        kind = "tweet" if re.fullmatch(r"\d{6,25}", raw) else "talk"
    return {"kind": kind, "base": base.strip(), "chunk": chunk, "ts": ts, "raw": anchor.strip()}


def resolve_anchor(cur, anchor: str) -> dict:
    """Resolve a documented anchor to concrete doc_id(s) in the index.

    Returns a dict with `ok` (the document exists), `ts_ok` (the cited timestamp was
    found when one was given), `doc_ids` and provenance about alias resolution.
    """
    a = parse_anchor(anchor)
    kind, base, chunk, ts = a["kind"], a["base"], a["chunk"], a["ts"]
    out = {
        "anchor": a["raw"],
        "kind": kind,
        "base": base,
        "ts": ts,
        "alias_used": None,
        "canonical": None,
        "doc_ids": [],
        "ts_ok": None,
        "ok": False,
        "note": None,
    }

    def ids_for(prefix: str):
        if chunk:
            return [r[0] for r in cur.execute(
                "SELECT doc_id FROM docs WHERE doc_id = ?", (f"{prefix}#{chunk}",))]
        return [r[0] for r in cur.execute(
            "SELECT doc_id FROM docs WHERE doc_id = ? OR doc_id LIKE ? ORDER BY doc_id",
            (prefix, prefix + "#%"))]

    if kind == "tweet":
        out["doc_ids"] = ids_for(f"tweet:{base}")
    elif kind == "article":
        out["canonical"] = f"article:{base}"
        out["doc_ids"] = ids_for(f"article:{base}")
    elif kind == "talk":
        slug = TALK_ALIASES.get(base, base)
        if slug != base:
            out["alias_used"] = base
        out["canonical"] = f"talk:{slug}"
        out["doc_ids"] = ids_for(f"talk:{slug}")
    else:  # pstack family
        for prefix in ("pstack_skill", "pstack_doc"):
            found = ids_for(f"{prefix}:{base}")
            if found:
                out["canonical"] = f"{prefix}:{base}"
                out["doc_ids"] = found
                break
        if not out["doc_ids"]:
            like = f"%:{base}"
            rows = cur.execute(
                "SELECT doc_id FROM docs WHERE source_type='pstack' AND (doc_id LIKE ? OR doc_id LIKE ?) ORDER BY doc_id",
                (like, like + "#%")).fetchall()
            out["doc_ids"] = [r[0] for r in rows]
            if out["doc_ids"]:
                out["canonical"] = out["doc_ids"][0].split("#")[0]

    out["ok"] = bool(out["doc_ids"])

    if ts and out["ok"]:
        if not VALID_TS_RE.fullmatch(ts):
            out["ts_ok"] = False
            out["note"] = f"invalid timestamp format: {ts!r} (expected MM:SS or HH:MM:SS)"
        elif kind == "talk":
            out = apply_talk_span(cur, out)
        else:
            hit_ids = []
            for form in timestamp_forms(ts):
                rx = _timestamp_regex(form)
                for doc_id in out["doc_ids"]:
                    row = cur.execute("SELECT content FROM docs WHERE doc_id = ?", (doc_id,)).fetchone()
                    if row and rx.search(row[0]) and doc_id not in hit_ids:
                        hit_ids.append(doc_id)
            out["ts_ok"] = bool(hit_ids)
            if hit_ids:
                out["doc_ids"] = hit_ids
            else:
                out["note"] = f"timestamp {ts} not found in {out['canonical']}"
    return out


def display_source(url_or_path: str) -> str:
    """Resolve corpus-relative paths stored in the index against the local corpus root."""
    if not url_or_path or url_or_path.startswith("http"):
        return url_or_path
    head, _, frag = url_or_path.partition("#")
    p = pathlib.Path(head)
    if not p.is_absolute():
        candidate = CORPUS_ROOT / head
        if candidate.exists():
            p = candidate
    return f"{p}#{frag}" if frag else str(p)


def main():
    parser = argparse.ArgumentParser(description="Search @poteto denoised canonical corpus (SQLite FTS5).")
    parser.add_argument("query", nargs="?", default="", help="English keywords (the corpus is English; expand Chinese questions into English terms)")
    parser.add_argument("--source", choices=["tweet", "article", "talk", "pstack"], help="Filter by source_type")
    parser.add_argument("--pillar", help="Filter tweets by JEV pillar (e.g. P2_ENV_CONSTRAINTS)")
    parser.add_argument("--use-case", choices=["CODE_REVIEW", "PROMPT_WORKFLOW", "MENTAL_MODEL", "OTHER"], help="Filter by use_case")
    parser.add_argument("--top-tweets", type=int, default=0, help="List top liked HIGH_SIGNAL tweets matching filters")
    parser.add_argument("--id", dest="doc_id", help="Fetch full content of a doc_id or a documented anchor (e.g. talk:all-code-is-slop@05:26)")
    parser.add_argument("--verify-id", dest="verify_id", help="Check whether a doc_id or documented anchor exists in the canonical DB")
    parser.add_argument("--limit", type=int, default=8, help="Max results (default 8)")
    parser.add_argument("--snippet-chars", type=int, default=500, help="Max excerpt chars per result")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    if args.limit <= 0:
        print(f"ERROR: --limit must be >= 1, got {args.limit}", file=sys.stderr)
        sys.exit(2)

    if not FTS_DB_PATH.exists():
        print(f"ERROR: Index not found at {FTS_DB_PATH}. Run build_corpus_index.py first.", file=sys.stderr)
        sys.exit(2)

    conn = sqlite3.connect(str(FTS_DB_PATH))
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    if args.verify_id:
        res = resolve_anchor(cur, args.verify_id)
        res["verified"] = bool(res["ok"] and (res["ts_ok"] in (None, True)))
        if res["doc_ids"]:
            row = cur.execute(
                "SELECT doc_id, source_type, title, date, url_or_path FROM docs WHERE doc_id = ?",
                (res["doc_ids"][0],)).fetchone()
            if row:
                res["resolved"] = dict(row)
                res["resolved"]["url_or_path"] = display_source(res["resolved"]["url_or_path"])
        print(json.dumps(res, ensure_ascii=False))
        sys.exit(0 if res["verified"] else 1)

    if args.doc_id:
        res = resolve_anchor(cur, args.doc_id)
        if not res["ok"]:
            print(f"NOT FOUND: {args.doc_id} ({res['note'] or 'no matching doc_id'})", file=sys.stderr)
            sys.exit(1)
        rows = [dict(r) for r in cur.execute(
            "SELECT * FROM docs WHERE doc_id IN (%s) ORDER BY doc_id" % ",".join("?" * len(res["doc_ids"])),
            res["doc_ids"]).fetchall()]
        for r in rows:
            r["url_or_path"] = display_source(r["url_or_path"])
        if args.json:
            print(json.dumps({"anchor": res["anchor"], "canonical": res["canonical"], "docs": rows}, ensure_ascii=False, indent=2))
        elif len(rows) == 1:
            r = rows[0]
            print(f"[{r['doc_id']}] {r['title']} | {r['date']} | {r['url_or_path']}\n---\n{r['content']}")
        else:
            print(f"{res['anchor']} -> {res['canonical']} ({len(rows)} chunks). Add #pN or @mm:ss to select one.\n")
            for r in rows:
                first = r["content"].strip().splitlines()[0][:100]
                print(f"  [{r['doc_id']}] {r['line_range']} | {first}")
        return

    if args.top_tweets > 0:
        clauses = ["source_type = 'tweet'", "signal = 'HIGH_SIGNAL'"]
        params = []
        if args.pillar:
            clauses.append("pillar = ?")
            params.append(args.pillar)
        if args.use_case:
            clauses.append("use_case = ?")
            params.append(args.use_case)
        sql = f"SELECT * FROM docs WHERE {' AND '.join(clauses)} ORDER BY likes DESC LIMIT ?"
        params.append(args.top_tweets)
        rows = [dict(r) for r in cur.execute(sql, params).fetchall()]
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        else:
            for i, r in enumerate(rows, 1):
                print(f"{i}. [{r['doc_id']}] ({r['pillar']} | {r['use_case']} | likes={r['likes']} | {r['date'][:16]})")
                print(f"   URL: {r['url_or_path']}")
                print(f"   {r['content'].replace(chr(10), ' ')[:args.snippet_chars]}\n")
        return

    if not args.query.strip():
        parser.print_help()
        sys.exit(1)

    fts_q = sanitize_fts_query(args.query)
    clauses = ["docs_fts MATCH ?"]
    params = [fts_q]
    if args.source:
        clauses.append("d.source_type = ?")
        params.append(args.source)
    if args.pillar:
        clauses.append("d.pillar = ?")
        params.append(args.pillar)
    if args.use_case:
        clauses.append("d.use_case = ?")
        params.append(args.use_case)

    sql = f"""
        SELECT d.doc_id, d.source_type, d.title, d.date, d.pillar, d.use_case,
               d.signal, d.likes, d.url_or_path, d.line_range, d.content,
               bm25(docs_fts) AS score
        FROM docs_fts
        JOIN docs d ON docs_fts.doc_id = d.doc_id
        WHERE {' AND '.join(clauses)}
        ORDER BY score ASC
        LIMIT ?
    """
    params.append(args.limit)
    rows = [dict(r) for r in cur.execute(sql, params).fetchall()]

    if args.json:
        for r in rows:
            r["excerpt"] = r["content"][: args.snippet_chars]
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print(f"Query: {args.query!r} -> FTS5: {fts_q} | Hits: {len(rows)}\n")
        for i, r in enumerate(rows, 1):
            excerpt = r["content"].strip().replace("\r\n", "\n")[: args.snippet_chars]
            print(f"### {i}. [{r['doc_id']}] ({r['source_type']} | {r['pillar']} | {r['date'][:16]} | likes={r['likes']})")
            print(f"- Source: {display_source(r['url_or_path'])}")
            print(f"- Excerpt:\n{excerpt}\n")


if __name__ == "__main__":
    main()
