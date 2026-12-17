# -*- coding: utf-8 -*-
"""
Build the denoised, JEV-classified, 4-source canonical corpus and SQLite FTS5 index
for the `poteto-advisor` skill.
"""

import concurrent.futures
import json
import os
import pathlib
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

CORPUS_ROOT = pathlib.Path(__file__).resolve().parent.parent / "research_corpus"
DISTILLED_DIR = CORPUS_ROOT / "distilled_corpus"
DISTILLED_DIR.mkdir(parents=True, exist_ok=True)

JEV_ENV_FILE = pathlib.Path(os.environ["TYPESAFE_ENV_FILE"]) if os.environ.get("TYPESAFE_ENV_FILE") else None
JEV_CACHE_PATH = DISTILLED_DIR / "jev_tweet_classifications.json"
CLEAN_TWEETS_PATH = DISTILLED_DIR / "clean_tweets_classified.jsonl"
FTS_DB_PATH = DISTILLED_DIR / "poteto_fts.sqlite"

# Canonical deduplicated primary talks (1 authoritative transcript per talk; zero 3rd-party recaps)
CANONICAL_TALKS = [
    ("2026-08-13_mts_agents_replace_swe", "2026-08-13", "Are Agents About to Replace Software Engineering? (MTS, Lauren Tan & Roshan Sadanani)", "2026-08-13_mts_agents_replace_swe_youtube_transcript.md"),
    ("2026-08-25_xai_grokbot_talk", "2026-08-25", "Cursor / Maven / xAI Grok Bot Engineering Talk (Lauren Tan & Colin)", "2026-08-25_xai_grokbot_talk_youtube_transcript.md"),
    ("2026-09-15_galaxy_day1_notes", "2026-09-15", "Grok Bot Galaxy Day 1 Structured Notes", "2026-09-15_galaxy_notes_day1.md"),
    ("2026-09-16_galaxy_day2_notes", "2026-09-16", "Grok Bot Galaxy Day 2 Structured Notes", "2026-09-15_galaxy_notes_day2.md"),
    ("2026-09-17_galaxy_day3_notes", "2026-09-17", "Grok Bot Galaxy Day 3 Structured Notes", "2026-09-15_galaxy_notes_day3.md"),
    ("2026-09-21_2500_prs_x_talk", "2026-09-21", "here's how i shipped 2,500 PRs last month to production (X Native Solo Talk)", "2026-09-21_x_native_2500_prs_video.md"),
    ("2026-09-27_peter_yang_14_bots", "2026-09-27", "We Built Grok Bot: 14 Best Bots (Peter Yang, Peng Zheng & Lauren Tan)", "2026-09-27_peter_yang_14_best_bots_youtube_transcript.md"),
    ("2026-10-02_matt_pocock_qa", "2026-10-02", "LIVE: Poteto on shipping 1,000's of PRs a month at SpaceX (Matt Pocock Q&A)", "2026-10-02_matt_pocock_live_interview_6hxp0SpGxz8_transcript.md"),
    ("2026-11-11_aie_all_code_is_slop", "2026-11-11", "All Code Is Slop (Except Mine) — AI Engineer Code SF Solo Keynote", "2026-11-11_aie_code_all_code_is_slop_youtube_transcript.md"),
    ("2026-11-11_aie_all_code_is_slop_slides", "2026-11-11", "All Code Is Slop — 23 Slides Transcript", "2026-11-11_aie_code_all_code_is_slop_23slides_transcript.md"),
    ("2026-11-14_yc_lightcone", "2026-11-14", "The Rise Of AI Coworkers (YC Lightcone, Lauren Tan & Roman Ugarte)", "2026-11-14_yc_lightcone_ai_coworkers_transcript.md"),
    ("2026-11-20_matt_palmer_qa", "2026-11-20", "Grok Bot Q&A with Lauren Tan (Matt Palmer, Full 86m)", "2026-11-20_matt_palmer_grok_bot_qa_youtube_transcript.md"),
    ("2026-12-04_latent_space_grokbot_1_0", "2026-12-04", "Why AI Agents Are Turning Into Bots — Grok Bot 1.0 (Latent Space, Lauren Tan & Matt Palmer)", "2026-12-04_swyx_grok_bot_1_0_deep_dive.md"),
    ("2026-09-26_perfology_team_of_ai_agents", "2026-09-26", "How a SpaceX AI Engineer Builds a Team of AI Agents (Perfology, hosted by Colin)", "2026-09-26_perfology_team_of_ai_agents_youtube_transcript.md"),
    ("2026-12-10_just_one_more_software_factory", "2026-12-10", "Just One More Software Factory Bro (X Live, Lauren Tan & Matt Palmer — no speaker labels)", "2026-12-10_just_one_more_software_factory_bro_lauren_matt_transcript.md"),
]


def load_jev_config():
    env = dict(os.environ)
    if JEV_ENV_FILE and JEV_ENV_FILE.exists():
        for line in JEV_ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip())
    key = env.get("TYPESAFE_API_KEY")
    model = env.get("TYPESAFE_MODEL", "jev-latest")
    if not key:
        raise RuntimeError("Missing TYPESAFE_API_KEY environment variable (or TYPESAFE_ENV_FILE)")
    return key, model


def clean_tweet_text(txt: str) -> str:
    s = re.sub(r"^(?:@\w+\s+)+", "", (txt or "").strip())
    s = re.sub(r"https?://\S+", "", s).strip()
    return s


def iso_date(raw: str) -> str:
    """Normalize the mixed date formats in the corpus to ISO-8601.

    Tweets carry Twitter's `Fri Oct 16 16:32:04 +0000 2026`, talks carry `2026-12-10`.
    Storing one sortable format keeps "newest first" queries honest.
    """
    s = (raw or "").strip()
    if not s:
        return ""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}([T ].*)?", s):
        return s
    try:
        return datetime.strptime(s, "%a %b %d %H:%M:%S %z %Y").isoformat()
    except ValueError:
        return s


def classify_one_jev(tweet: dict, api_key: str, model: str):
    tid = str(tweet.get("id"))
    txt = (tweet.get("text") or "").strip()
    is_reply = txt.startswith("@")
    likes = int(tweet.get("favoriteCount") or 0)

    body = {
        "model": model,
        "state": {
            "tweet_text": txt[:1200],
            "is_reply": is_reply,
            "likes": likes,
            "created_at": str(tweet.get("createdAt") or ""),
        },
        "questions": {
            "signal": {
                "type": "choice",
                "criteria": {
                    "HIGH_SIGNAL": "Contains reusable engineering, software architecture, AI coding, prompting, agent workflow, verification, skill design, product taste, or technical career insight from Lauren Tan.",
                    "PRODUCT_DEMO": "Announces or demos a Grok Bot, Cursor, pstack, or feature update without deep reusable engineering methodology.",
                    "NOISE": "Casual social chat, joke/meme, thank you, emoji, customer support triage/cc, bug report ack, or non-reusable chit-chat.",
                },
                "instructions": "Evaluate whether this tweet by @poteto (Lauren Tan) carries reusable engineering/AI thinking.",
            },
            "pillar": {
                "type": "choice",
                "criteria": {
                    "P1_INTENT_PROMPTING": "Prompting tactics, intent clarity, in-your-own-words, sharpen, reframe, writing as thinking.",
                    "P2_ENV_CONSTRAINTS": "Codebase architecture, lint rules, types, CI, Dune, banning comments/useEffect, encoding lessons in structure.",
                    "P3_VERIFICATION": "Verification loops, testing, CDP, feature maps, deterministic CLIs, formal verification (TLA+/Lean), benchmarks.",
                    "P4_DESIGN_PROTOTYPE": "Prototyping with code, first principles, attacking premises, subtracting/deleting code, domain modeling.",
                    "P5_AGENTS_ORCHESTRATION": "Trust ladder, parallel agents, inner/outer loops, Grok Bot routines/webhooks, delegation, multi-agent coordination.",
                    "P6_SKILLS_EVALS": "Skill design, pstack structure, context window hygiene, evals, ablation, recall/reflect.",
                    "P7_TASTE_PRODUCT": "Product taste, internal dogfooding, PMF, shipping real value vs productivity theater, career/engineering philosophy.",
                    "NONE": "Does not fit any pillar / noise.",
                },
                "instructions": "Select the single best-matching cognitive pillar.",
            },
            "use_case": {
                "type": "choice",
                "criteria": {
                    "CODE_REVIEW": "Directly actionable when reviewing code, debugging bugs, refactoring, designing APIs/types/lint/tests.",
                    "PROMPT_WORKFLOW": "Actionable for prompting AI agents, structuring workflows, orchestration, or using skills.",
                    "MENTAL_MODEL": "Strategic perspective, mental model, trade-off, or career/team insight.",
                    "OTHER": "Product announcement, support, or noise.",
                },
                "instructions": "Select the primary practical use case for an engineering advisor skill.",
            },
        },
    }

    payload = json.dumps(body).encode("utf-8")
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                "https://api.typesafe.ai/v1/systemone",
                data=payload,
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=25) as resp:
                res = json.loads(resp.read().decode("utf-8"))
            ans = res.get("answers", {})
            return tid, {
                "signal": ans["signal"]["choice"],
                "signal_conf": round(float(ans["signal"]["confidence"]), 3),
                "pillar": ans["pillar"]["choice"],
                "pillar_conf": round(float(ans["pillar"]["confidence"]), 3),
                "use_case": ans["use_case"]["choice"],
                "use_case_conf": round(float(ans["use_case"]["confidence"]), 3),
            }
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and attempt < 3:
                time.sleep(0.8 * (2**attempt))
                continue
            return tid, {"error": f"HTTP {e.code}"}
        except Exception as e:
            if attempt < 3:
                time.sleep(0.8 * (2**attempt))
                continue
            return tid, {"error": str(e)}
    return tid, {"error": "exhausted"}


def run_jev_classification(offline: bool = True):
    tweets = json.load(open(CORPUS_ROOT / "poteto_all_collected.json", encoding="utf-8"))
    cache = {}
    if JEV_CACHE_PATH.exists():
        try:
            cache = json.load(open(JEV_CACHE_PATH, encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SystemExit(
                f"ERROR: Corrupt JEV classification cache at {JEV_CACHE_PATH}: {exc}. "
                "Restore a valid cache before rebuilding."
            )
        if not isinstance(cache, dict):
            raise SystemExit(f"ERROR: Expected JSON object in {JEV_CACHE_PATH}, got {type(cache).__name__}.")

    candidates = []
    skipped_rt = 0
    skipped_short = 0
    for t in tweets:
        txt = (t.get("text") or "").strip()
        if txt.startswith("RT @"):
            skipped_rt += 1
            continue
        clean = clean_tweet_text(txt)
        likes = int(t.get("favoriteCount") or 0)
        # Keep if >= 40 clean chars OR >= 30 likes with >= 15 clean chars
        if len(clean) < 40 and not (likes >= 30 and len(clean) >= 15):
            skipped_short += 1
            continue
        candidates.append(t)

    todo = [t for t in candidates if str(t.get("id")) not in cache or "error" in cache.get(str(t.get("id")), {})]
    print(
        f"Total tweets: {len(tweets)} | Skipped RT: {skipped_rt} | Skipped short/ack: {skipped_short} "
        f"| Candidate pool: {len(candidates)} | Cached: {len(candidates) - len(todo)} | To classify via JEV: {len(todo)}",
        flush=True,
    )

    if todo:
        if offline:
            raise SystemExit(
                f"OFFLINE: {len(todo)} candidate tweets have no cached JEV classification. "
                "Pass --online explicitly (needs TYPESAFE_API_KEY) or restore the cache."
            )
        api_key, model = load_jev_config()
        t0 = time.time()
        done = 0
        errors = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            futs = [pool.submit(classify_one_jev, t, api_key, model) for t in todo]
            for fut in concurrent.futures.as_completed(futs):
                tid, res = fut.result()
                cache[tid] = res
                done += 1
                if "error" in res:
                    errors += 1
                if done % 200 == 0 or done == len(todo):
                    with open(JEV_CACHE_PATH, "w", encoding="utf-8") as f:
                        json.dump(cache, f, ensure_ascii=False)
                    rate = done / max(time.time() - t0, 0.1)
                    print(
                        f"  JEV progress: {done}/{len(todo)} ({rate:.1f} tweets/s, errors={errors})",
                        flush=True,
                    )

    # Save enriched clean_tweets_classified.jsonl
    sig_cnt = Counter()
    pil_cnt = Counter()
    uc_cnt = Counter()
    enriched = []
    for t in candidates:
        tid = str(t.get("id"))
        cls = cache.get(tid, {})
        if "error" in cls or not cls:
            continue
        sig_cnt[cls["signal"]] += 1
        if cls["signal"] == "HIGH_SIGNAL":
            pil_cnt[cls["pillar"]] += 1
            uc_cnt[cls["use_case"]] += 1
        rec = {
            "id": tid,
            "createdAt": t.get("createdAt") or "",
            "url": t.get("url") or f"https://x.com/poteto/status/{tid}",
            "likes": int(t.get("favoriteCount") or 0),
            "retweets": int(t.get("retweetCount") or 0),
            "replies": int(t.get("replyCount") or 0),
            "views": int(t.get("viewCount") or 0),
            "is_reply": (t.get("text") or "").strip().startswith("@"),
            "text": (t.get("text") or "").strip(),
            **cls,
        }
        enriched.append(rec)

    with open(CLEAN_TWEETS_PATH, "w", encoding="utf-8") as f:
        for r in enriched:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print("\n=== JEV CLASSIFICATION SUMMARY ===")
    print("Signal breakdown:", dict(sig_cnt))
    print("HIGH_SIGNAL by pillar:", dict(sorted(pil_cnt.items())))
    print("HIGH_SIGNAL by use_case:", dict(sorted(uc_cnt.items())))
    return enriched


def chunk_markdown(text: str, max_chars: int = 2400):
    """Split markdown into clean semantic chunks preserving line ranges."""
    lines = text.splitlines()
    chunks = []
    cur = []
    cur_len = 0
    start_line = 1
    for idx, line in enumerate(lines, 1):
        is_heading = line.startswith("#") or line.startswith("## ")
        if cur and ((is_heading and cur_len > 600) or (cur_len + len(line) > max_chars)):
            chunks.append((start_line, idx - 1, "\n".join(cur)))
            cur = [line]
            cur_len = len(line)
            start_line = idx
        else:
            cur.append(line)
            cur_len += len(line) + 1
    if cur:
        chunks.append((start_line, len(lines), "\n".join(cur)))
    return chunks


def build_fts5_index(enriched_tweets):
    tmp_db_path = FTS_DB_PATH.with_suffix(".sqlite.tmp")
    if tmp_db_path.exists():
        tmp_db_path.unlink()
    conn = sqlite3.connect(str(tmp_db_path))
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE docs (
            doc_id TEXT PRIMARY KEY,
            source_type TEXT,
            title TEXT,
            date TEXT,
            pillar TEXT,
            use_case TEXT,
            signal TEXT,
            likes INTEGER,
            url_or_path TEXT,
            line_range TEXT,
            content TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE VIRTUAL TABLE docs_fts USING fts5(
            doc_id UNINDEXED,
            source_type UNINDEXED,
            pillar UNINDEXED,
            use_case UNINDEXED,
            title,
            content,
            tokenize='porter unicode61'
        )
        """
    )

    rows = []

    # 1. Tweets (index HIGH_SIGNAL + PRODUCT_DEMO; exclude pure NOISE from primary index)
    for r in enriched_tweets:
        if r["signal"] == "NOISE":
            continue
        doc_id = f"tweet:{r['id']}"
        title = f"@poteto tweet ({r['createdAt'][:16]}, likes={r['likes']}, {'reply' if r['is_reply'] else 'original'})"
        rows.append(
            (
                doc_id,
                "tweet",
                title,
                iso_date(r["createdAt"]),
                r["pillar"],
                r["use_case"],
                r["signal"],
                r["likes"],
                r["url"],
                "",
                r["text"],
            )
        )

    # 2. 8 X Articles (split by `# Article ...`)
    art_path = CORPUS_ROOT / "poteto_articles.md"
    art_text = art_path.read_text(encoding="utf-8")
    art_lines = art_text.splitlines()
    art_starts = [i for i, l in enumerate(art_lines) if l.startswith("# Article ")]
    art_starts.append(len(art_lines))
    for i in range(len(art_starts) - 1):
        s_idx, e_idx = art_starts[i], art_starts[i + 1]
        header = art_lines[s_idx]
        m = re.match(r"# Article (\d+): (.+)", header)
        aid = m.group(1) if m else str(i + 1)
        atitle = m.group(2).strip() if m else header
        section = "\n".join(art_lines[s_idx:e_idx])
        for c_i, (l1, l2, chunk) in enumerate(chunk_markdown(section, max_chars=2600), 1):
            abs_l1 = s_idx + l1
            abs_l2 = s_idx + l2
            rows.append(
                (
                    f"article:{aid}#p{c_i}",
                    "article",
                    f"X Article: {atitle}",
                    "2026",
                    "ALL",
                    "MENTAL_MODEL",
                    "HIGH_SIGNAL",
                    0,
                    f"poteto_articles.md#L{abs_l1}-L{abs_l2}",
                    f"L{abs_l1}-L{abs_l2}",
                    chunk,
                )
            )

    # 3. Canonical Primary Talks (deduplicated, zero 3rd-party recaps)
    talks_dir = CORPUS_ROOT / "talks"
    for slug, date_str, title, fname in CANONICAL_TALKS:
        fpath = talks_dir / fname
        if not fpath.exists():
            cur.close()
            conn.close()
            tmp_db_path.unlink(missing_ok=True)
            raise SystemExit(f"ERROR: Missing canonical talk file: {fpath}")
        txt = fpath.read_text(encoding="utf-8", errors="ignore")
        for c_i, (l1, l2, chunk) in enumerate(chunk_markdown(txt, max_chars=2600), 1):
            rows.append(
                (
                    f"talk:{slug}#p{c_i}",
                    "talk",
                    title,
                    date_str,
                    "ALL",
                    "MENTAL_MODEL",
                    "HIGH_SIGNAL",
                    0,
                    f"talks/{fname}#L{l1}-L{l2}",
                    f"L{l1}-L{l2}",
                    chunk,
                )
            )

    # 4. pstack Playbooks (01..10) + 60 Skills
    pstack_dir = CORPUS_ROOT / "pstack_docs"
    for p in sorted(pstack_dir.glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for c_i, (l1, l2, chunk) in enumerate(chunk_markdown(txt, max_chars=2600), 1):
            rows.append(
                (
                    f"pstack_doc:{p.stem}#p{c_i}",
                    "pstack",
                    f"pstack guide: {p.stem}",
                    "2026",
                    "P6_SKILLS_EVALS",
                    "CODE_REVIEW",
                    "HIGH_SIGNAL",
                    0,
                    f"pstack_docs/{p.name}#L{l1}-L{l2}",
                    f"L{l1}-L{l2}",
                    chunk,
                )
            )

    for p in sorted((pstack_dir / "skills").glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        uc = "CODE_REVIEW" if any(k in p.stem for k in ("principle-", "interrogate", "unslop", "no-comments", "blast-radius", "tdd", "typescript", "statechart", "verify")) else "PROMPT_WORKFLOW"
        rows.append(
            (
                f"pstack_skill:{p.stem}",
                "pstack",
                f"pstack skill: /{p.stem}",
                "2026",
                "P6_SKILLS_EVALS",
                uc,
                "HIGH_SIGNAL",
                0,
                f"pstack_docs/skills/{p.name}",
                f"L1-L{len(txt.splitlines())}",
                txt,
            )
        )

    cur.executemany("INSERT INTO docs VALUES (?,?,?,?,?,?,?,?,?,?,?)", rows)
    cur.executemany(
        "INSERT INTO docs_fts (doc_id, source_type, pillar, use_case, title, content) VALUES (?,?,?,?,?,?)",
        [(r[0], r[1], r[4], r[5], r[2], r[10]) for r in rows],
    )
    conn.commit()

    by_src = Counter(r[1] for r in rows)
    cur.close()
    conn.close()
    os.replace(tmp_db_path, FTS_DB_PATH)
    print(f"\nBuilt FTS5 index at {FTS_DB_PATH} ({FTS_DB_PATH.stat().st_size/1024:.1f} KB)")
    print("Indexed chunks by source_type:", dict(by_src), "| Total chunks:", len(rows))


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="Rebuild the denoised poteto corpus + FTS5 index (offline by default).")
    ap.add_argument(
        "--offline",
        action="store_true",
        help="Offline mode (default): fail if any candidate tweet lacks a cached JEV label.",
    )
    ap.add_argument(
        "--online",
        action="store_true",
        help="Explicitly allow calling the JEV API for uncached tweets (requires TYPESAFE_API_KEY).",
    )
    cli = ap.parse_args()
    if cli.offline and cli.online:
        ap.error("Cannot combine --offline and --online.")
    enriched = run_jev_classification(offline=not cli.online)
    build_fts5_index(enriched)
