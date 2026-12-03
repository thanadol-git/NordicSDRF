#!/usr/bin/env python3
"""Build the blocked backlog: tables/blocked.tsv + annotations/BLOCKED.md.

Scores recoverability from each annotations/<PXD>.BLOCKED.md (same signals as
the Sweden unblock pilot) and attaches country/city from city manifests.

    python3 scripts/blocked_inventory.py
    python3 scripts/blocked_inventory.py --country sweden
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from update_status import ACCESSION_RE, ROOT, load_corpus, manifest_ids  # noqa: E402

ANN = ROOT / "annotations"
TABLES = ROOT / "tables"
REASON_TAGS = (
    ("tmt_map", re.compile(r"\b(tmt|tmpro|itraq|isobaric|reporter.?channel|channel.?map)\b", re.I)),
    ("opaque_filenames", re.compile(r"\b(opaque|sample\d{1,3}|unmapped|filename|cryptic)\b", re.I)),
    ("author_needed", re.compile(r"\b(author|corresponding|upon request|depositor|contact)\b", re.I)),
    ("archive_unreadable", re.compile(r"\b(rar|zip|archive|too large|byte.?range|uninspectable)\b", re.I)),
    ("metadata_conflict", re.compile(r"\b(conflict|contradict|disagree|vs\.? paper|vs\.? pride)\b", re.I)),
    ("supplement_paywall", re.compile(r"\b(paywall|403|supplement.*(closed|locked)|behind.?pay)\b", re.I)),
    ("review_template", re.compile(r"\b(review (rejected|failed)|acquisition method|not available)\b", re.I)),
)

SCORE_PATTERNS: list[tuple[str, int, re.Pattern[str]]] = [
    ("mq/design", 4, re.compile(
        r"\b(maxquant|mqpar|experimentalDesign|proteome.?discoverer|\.pdResult|"
        r"sample_description|design\.xlsx|design\.tsv|sdrf)\b", re.I)),
    ("supp/paper", 3, re.compile(r"\b(supplement|supp\.?\s*table|PMC\d+|doi:|full.?text)\b", re.I)),
    ("filenames", 2, re.compile(r"\b(filename|RAW|file list|run name)\b", re.I)),
    ("prior-draft", 2, re.compile(r"\b(prior|previous|re-?screen|still blocked|draft)\b", re.I)),
    ("mixed-partial-possible", 3, re.compile(r"\b(partial|LFQ only|subset|one arm|mapped arm)\b", re.I)),
    ("explicit-invent-ban", 1, re.compile(r"\b(invent|fabricat|guess|without invent)\b", re.I)),
]
HARD_PATTERNS = re.compile(
    r"\b(author.*(needed|required|request)|upon request|paywall|403|"
    r"no public|not publicly|cannot be recovered from public)\b",
    re.I,
)


def pxd_locations(cfg: dict) -> dict[str, tuple[str, str]]:
    """Map PXD → (country, city_slug) from manifests (first hit wins)."""
    loc: dict[str, tuple[str, str]] = {}
    for country, cdata in (cfg.get("countries") or {}).items():
        for slug, city in (cdata.get("cities") or {}).items():
            for pxd in manifest_ids(country, slug, city):
                loc.setdefault(pxd, (country, slug))
    return loc


def score_note(text: str) -> tuple[int, list[str], bool, list[str]]:
    reasons: list[str] = []
    score = 0
    for label, pts, pat in SCORE_PATTERNS:
        if pat.search(text):
            reasons.append(label)
            score += pts
    hard = bool(HARD_PATTERNS.search(text))
    if hard:
        score = max(0, score - 4)
    tags = [name for name, pat in REASON_TAGS if pat.search(text)]
    return score, reasons, hard, tags


def blocked_files() -> list[Path]:
    return sorted(ANN.glob("*.BLOCKED.md"), key=lambda p: p.name)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--country", help="limit rollup/table rows to one country")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    locs = pxd_locations(cfg)
    corpus, _ = load_corpus(cfg, "local")
    today = dt.date.today().isoformat()

    rows: list[dict[str, str]] = []
    for path in blocked_files():
        stem = path.name.split(".")[0]
        # PXD048346-culture.BLOCKED.md → keep full stem for file identity; accession = leading PXD
        m = re.match(r"((?:PXD|PAD)\d+)", stem)
        if not m:
            continue
        pxd = m.group(1)
        text = path.read_text(errors="replace")
        score, reasons, hard, tags = score_note(text)
        country, city = locs.get(pxd, ("", ""))
        if args.country and country != args.country:
            continue
        title = next((ln.strip() for ln in text.splitlines() if ln.startswith("#")), f"# {pxd}")
        rows.append({
            "accession": pxd,
            "stem": stem,
            "country": country,
            "city": city,
            "score": str(score),
            "hard": "true" if hard else "false",
            "in_corpus": "true" if pxd in corpus else "false",
            "reasons": ",".join(reasons),
            "tags": ",".join(tags),
            "blocked_bytes": str(len(text.encode())),
            "title_line": title[:120],
            "path": str(path.relative_to(ROOT)),
        })

    rows.sort(key=lambda r: (-int(r["score"]), r["country"], r["city"], r["accession"]))

    TABLES.mkdir(parents=True, exist_ok=True)
    out_tsv = TABLES / "blocked.tsv"
    fields = ["accession", "stem", "country", "city", "score", "hard", "in_corpus", "reasons", "tags",
              "blocked_bytes", "title_line", "path"]
    with out_tsv.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    # Rollup for update_status.blocked_ids() and humans
    by_tag: dict[str, int] = {}
    for r in rows:
        for t in (r["tags"].split(",") if r["tags"] else ["untagged"]):
            by_tag[t] = by_tag.get(t, 0) + 1
    lines = [
        f"# BLOCKED — campaign rollup ({today})",
        "",
        f"Generated by `scripts/blocked_inventory.py`. Per-PXD notes live beside this file.",
        f"**{len(rows)}** blocked file(s). Detail: `tables/blocked.tsv`.",
        "",
        "## Reason tags",
        "",
    ]
    for tag, n in sorted(by_tag.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"- `{tag}`: {n}")
    lines += ["", "## Accessions (score desc)", ""]
    for r in rows:
        loc = f"{r['country']}/{r['city']}" if r["country"] else "?"
        hard = " hard" if r["hard"] == "true" else ""
        lines.append(
            f"- {r['accession']}  score={r['score']}{hard}  {loc}  "
            f"tags={r['tags'] or '-'}  ({r['stem']})"
        )
    lines.append("")
    (ANN / "BLOCKED.md").write_text("\n".join(lines))

    print(f"wrote {out_tsv.relative_to(ROOT)} ({len(rows)} rows)")
    print(f"wrote {(ANN / 'BLOCKED.md').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
