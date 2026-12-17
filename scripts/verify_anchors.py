# -*- coding: utf-8 -*-
"""
Deterministic citation checker for the `poteto-advisor` skill.

Two independent guarantees, both mechanical:

1. Anchor resolution — every `[tweet:ID]` / `[article:ID]` / `[talk:slug@ts]` /
   `[pstack:name]` anchor in `SKILL.md` and `references/*.md` must resolve to a real
   document in the canonical FTS5 index. Talk transcripts mark paragraph *starts*
   (e.g. `7:19`, then `7:49`), so a cited time is verified when it falls inside a
   real paragraph span of the cited talk — not only on an exact marker.

2. Quote fidelity — every blockquote that carries an anchor must actually appear in
   the cited source (exact-ish for tweets/articles, 5-gram recall for ASR talks).

Usage:
  python scripts/verify_anchors.py                # human-readable report, exit 1 on failure
  python scripts/verify_anchors.py --json         # machine-readable report
  python scripts/verify_anchors.py --quiet        # only print failures
  python scripts/verify_anchors.py --no-quotes    # skip the quote-fidelity pass

Exit codes: 0 = everything verified, 1 = at least one failure, 2 = index missing.
"""

import argparse
import json
import pathlib
import re
import sqlite3
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from search_poteto import (  # noqa: E402
    FTS_DB_PATH,
    resolve_anchor,
    talk_paragraphs,
    to_seconds,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_FILES = [ROOT / "SKILL.md"] + sorted((ROOT / "references").glob("*.md"))
ANCHOR_RE = re.compile(r"\[(tweet|article|talk|pstack(?:_skill|_doc)?):([^\]\s]+)\]")
QUOTE_SEG_RE = re.compile(r"[\"“]([^\"“”]{12,})[\"”]")
TS_SHORTHAND_RE = re.compile(r"@(\d{1,2}:\d{2}(?::\d{2})?)")


_NUM_WORDS = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
    "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
    "eleven": "11", "twelve": "12", "thirteen": "13", "fourteen": "14",
    "fifteen": "15", "sixteen": "16", "seventeen": "17", "eighteen": "18",
    "nineteen": "19", "twenty": "20", "thirty": "30", "forty": "40",
    "fifty": "50", "sixty": "60", "seventy": "70", "eighty": "80", "ninety": "90",
}
_NUM_RE = re.compile(r"\b(" + "|".join(_NUM_WORDS) + r")\b(\s+percent)?", re.IGNORECASE)


def normalize_numbers(text: str) -> str:
    """ASR spells numbers out ("twenty percent") while references write "20%"."""
    return _NUM_RE.sub(lambda m: _NUM_WORDS[m.group(1).lower()] + (" percent" if m.group(2) else ""), text)


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", " ", normalize_numbers(text).lower()).split()


TS_ANY_RE = re.compile(r"(?<!\d)\d{1,2}:\d{2}(?::\d{2})?(?!\d)")


def strip_timestamps(text: str) -> str:
    """Transcripts interleave timestamps inside sentences; they break n-gram matching."""
    return TS_ANY_RE.sub(" ", text)


def ngram_recall(quote_words, doc_words, n: int = 5) -> float:
    if len(quote_words) < n:
        return 1.0 if all(w in doc_words for w in quote_words) else 0.0
    grams = [" ".join(quote_words[i:i + n]) for i in range(len(quote_words) - n + 1)]
    doc_text = " ".join(doc_words)
    return sum(1 for g in grams if g in doc_text) / len(grams)


def quote_recall(quote: str, doc_words, n: int = 5) -> float:
    """Recall of an elided quote: every part around `...` must match on its own."""
    parts = [p.strip() for p in re.split(r"\.\.\.|…", quote) if len(p.split()) >= 3]
    if not parts:
        return ngram_recall(norm(quote), doc_words, n)
    return min(ngram_recall(norm(p), doc_words, n) for p in parts)


def nearest_timestamps(cur, doc_ids, ts: str, k: int = 3):
    """Closest timestamps actually present in the cited talk, for fixing a wrong citation."""
    paras = talk_paragraphs(cur, doc_ids)
    if not paras:
        return []
    seen = {}
    for sec, form, _ in paras:
        seen.setdefault(sec, form)
    target = to_seconds(ts)
    return [seen[s] for s in sorted(seen, key=lambda s: abs(s - target))[:k]]


QUOTE_SEG_RE = re.compile(r"[\"“]([^\"“”]{12,})[\"”]")
TS_SHORTHAND_RE = re.compile(r"@(\d{1,2}:\d{2}(?::\d{2})?)")


def collect_quotes(text: str):
    """Yield (quote_text, anchor) for English quoted text that carries an anchor.

    Only the text inside quotation marks is compared; anchors, Chinese commentary
    and markdown markup around it are stripped first. A shorthand such as
    `（配 `@08:20`："..."）` is paired with the talk anchor it follows.
    """
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not line.lstrip().startswith(">"):
            continue
        segs = [(m.start(), m.group(1)) for m in QUOTE_SEG_RE.finditer(line)]
        if not segs:
            continue
        anchors = [(m.start(), f"{m.group(1)}:{m.group(2)}")
                   for m in ANCHOR_RE.finditer(line) if not m.group(2).startswith("<")]
        for pos, quote in segs:
            if len(quote.split()) < 4:
                continue
            after = [a for p, a in anchors if p > pos]
            before = [(p, a) for p, a in anchors if p < pos]
            anchor = after[0] if after else None
            if anchor is None and before:
                prev_pos, prev_anchor = before[-1]
                shorthand = [m for m in TS_SHORTHAND_RE.finditer(line) if prev_pos < m.start() < pos]
                if prev_anchor.startswith("talk:") and shorthand:
                    anchor = f"{prev_anchor.split('@')[0]}@{shorthand[-1].group(1)}"
                else:
                    anchor = prev_anchor
            if anchor is None:
                for j in range(i + 1, min(i + 3, len(lines))):
                    found = ANCHOR_RE.findall(lines[j])
                    found = [f"{k}:{v}" for k, v in found if not v.startswith("<")]
                    if found:
                        anchor = found[0]
                        break
            if anchor:
                yield quote.strip(), anchor


def main():
    ap = argparse.ArgumentParser(description="Verify every citation anchor against the canonical index.")
    ap.add_argument("files", nargs="*", help="Markdown files to scan (default: SKILL.md + references/*.md)")
    ap.add_argument("--json", action="store_true", help="Machine-readable output")
    ap.add_argument("--quiet", action="store_true", help="Print failures only")
    ap.add_argument("--no-quotes", action="store_true", help="Skip the quote-fidelity pass")
    ap.add_argument("--strict-span", action="store_true",
                    help="Talk quotes must appear in the paragraph at the cited timestamp, not just somewhere in the talk")
    args = ap.parse_args()

    if not FTS_DB_PATH.exists():
        print(f"ERROR: index not found at {FTS_DB_PATH}. Run build_corpus_index.py first.", file=sys.stderr)
        sys.exit(2)

    files = [pathlib.Path(f) for f in args.files] if args.files else DEFAULT_FILES
    conn = sqlite3.connect(str(FTS_DB_PATH))
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    results = []
    quote_results = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        for kind, value in ANCHOR_RE.findall(text):
            if value.startswith("<"):  # legend placeholder such as [tweet:<id>]
                continue
            anchor = f"{kind}:{value}"
            res = resolve_anchor(cur, anchor)
            status = "PASS"
            if not res["ok"]:
                status = "MISSING"
            elif res["ts_ok"] is False:
                status = "TS_MISS"
            results.append({
                "file": f.name,
                "anchor": anchor,
                "status": status,
                "canonical": res["canonical"],
                "alias_used": res["alias_used"],
                "doc_ids": res["doc_ids"][:3],
                "note": res["note"],
            })

        if args.no_quotes:
            continue
        for quote, anchor in collect_quotes(text):
            res = resolve_anchor(cur, anchor)
            if not res["ok"]:
                quote_results.append({"file": f.name, "anchor": anchor, "status": "ANCHOR_MISSING",
                                      "quote": quote[:120], "recall": None})
                continue
            if anchor.startswith("talk:"):
                # ASR text: by default compare against the whole talk (chunks can split a
                # quote); --strict-span requires the quote inside the cited paragraph.
                slug = res["canonical"]
                if args.strict_span:
                    # a sentence can straddle two paragraphs, so allow the next chunk too
                    ids = list(res["doc_ids"])
                    for doc_id in list(ids):
                        head, _, num = doc_id.rpartition("#p")
                        if num.isdigit():
                            nxt = f"{head}#p{int(num) + 1}"
                            if cur.execute("SELECT 1 FROM docs WHERE doc_id = ?", (nxt,)).fetchone():
                                ids.append(nxt)
                    rows = cur.execute(
                        "SELECT content FROM docs WHERE doc_id IN (%s)" % ",".join("?" * len(ids)), ids).fetchall()
                else:
                    rows = cur.execute("SELECT content FROM docs WHERE doc_id LIKE ?", (slug + "#%",)).fetchall()
                doc_words = norm(strip_timestamps(" ".join(r[0] for r in rows)))
                threshold = 0.5
            else:
                rows = cur.execute(
                    "SELECT content FROM docs WHERE doc_id IN (%s)" % ",".join("?" * len(res["doc_ids"])),
                    res["doc_ids"]).fetchall()
                doc_words = norm(strip_timestamps(" ".join(r[0] for r in rows)))
                threshold = 0.8
            recall = quote_recall(quote, doc_words)
            quote_results.append({
                "file": f.name,
                "anchor": anchor,
                "status": "PASS" if recall >= threshold else "QUOTE_MISS",
                "quote": quote[:120],
                "recall": round(recall, 2),
                "threshold": threshold,
            })

    failures = [r for r in results if r["status"] != "PASS"]
    quote_failures = [r for r in quote_results if r["status"] != "PASS"]
    by_status = {}
    by_kind = {}
    for r in results:
        by_status[r["status"]] = by_status.get(r["status"], 0) + 1
        k = r["anchor"].split(":", 1)[0]
        by_kind.setdefault(k, {"PASS": 0, "MISSING": 0, "TS_MISS": 0})[r["status"]] += 1

    if args.json:
        print(json.dumps({
            "total_anchors": len(results),
            "by_status": by_status,
            "by_kind": by_kind,
            "anchor_failures": failures,
            "quotes_checked": len(quote_results),
            "quote_failures": quote_failures,
        }, ensure_ascii=False, indent=2))
    else:
        if not args.quiet:
            print(f"Scanned {len(files)} files | anchors: {len(results)} | {by_status}")
            for k, v in by_kind.items():
                print(f"  {k:14s} pass={v['PASS']:4d} missing={v['MISSING']:3d} ts_miss={v['TS_MISS']:3d}")
            if not args.no_quotes:
                qp = sum(1 for r in quote_results if r["status"] == "PASS")
                print(f"Quotes checked: {len(quote_results)} | pass={qp} | fail={len(quote_failures)}")
            print()
        if failures:
            print(f"ANCHOR FAILURES ({len(failures)}):")
            for r in failures:
                line = f"  [{r['status']}] {r['file']} {r['anchor']}"
                if r["canonical"]:
                    line += f"  -> {r['canonical']}"
                print(line)
                if r["note"]:
                    print(f"        {r['note']}")
        if quote_failures:
            print(f"QUOTE FAILURES ({len(quote_failures)}):")
            for r in quote_failures:
                print(f"  [{r['status']}] {r['file']} {r['anchor']} recall={r['recall']}")
                print(f"        {r['quote']}")
        if not failures and not quote_failures:
            print("All anchors and quotes verified.")

    sys.exit(1 if (failures or quote_failures) else 0)


if __name__ == "__main__":
    main()
