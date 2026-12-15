#!/usr/bin/env python3
"""Nordic showcase wrapper around ``sdrf-tools audit-corpus``.

Builds the Nordic accession list from ``lists/{sweden,denmark,norway,finland,iceland}/``
and runs the sdrf-skills corpus triage against the attached BigBio checkout plus
local ``annotations/``.

Examples::

    python3 scripts/audit_nordic_corpus.py
    python3 scripts/audit_nordic_corpus.py --deep --limit 50
    python3 scripts/audit_nordic_corpus.py -o deep/nordic/audits/full.json
    python3 scripts/run_nordic_batch.py promote_pilot5   # batch + logs/
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NORDIC = ("sweden", "denmark", "norway", "finland", "iceland")
PXD_RE = re.compile(r"PXD\d{6}")


def nordic_accessions() -> list[str]:
    found: set[str] = set()
    for country in NORDIC:
        d = ROOT / "lists" / country
        if not d.is_dir():
            continue
        for path in d.glob("*.txt"):
            found.update(PXD_RE.findall(path.read_text(errors="replace").upper()))
    return sorted(found)


def default_bigbio() -> Path:
    sibling = ROOT.parent / "sdrf-annotated-datasets"
    if sibling.is_dir():
        return sibling
    return Path("sdrf-annotated-datasets")


def resolve_sdrf_tools() -> list[str]:
    candidates = [
        ROOT.parent / "sdrf-skills" / ".venv" / "bin" / "sdrf-tools",
        Path("sdrf-tools"),
    ]
    for c in candidates:
        if isinstance(c, Path) and c.is_file():
            return [str(c)]
    return [sys.executable, "-m", "tools"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=None, help="BigBio checkout (datasets/ + sandbox/)")
    ap.add_argument(
        "--accessions",
        type=Path,
        default=None,
        help="Optional accession list (default: all Nordic lists)",
    )
    ap.add_argument("--deep", action="store_true", help="Run structure/score/check on existing SDRFs")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument(
        "-o", "--output",
        type=Path,
        default=ROOT / "deep" / "nordic" / "audits" / "full.json",
    )
    ap.add_argument(
        "--tsv",
        type=Path,
        default=ROOT / "deep" / "nordic" / "audits" / "full.tsv",
    )
    ap.add_argument("--max-rows", type=int, default=60)
    args = ap.parse_args()

    out_dir = ROOT / "deep" / "nordic"
    acc_dir = out_dir / "accessions"
    audits_dir = out_dir / "audits"
    for d in (out_dir, acc_dir, audits_dir):
        d.mkdir(parents=True, exist_ok=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.tsv.parent.mkdir(parents=True, exist_ok=True)

    if args.accessions is not None:
        acc_path = args.accessions.resolve()
        accessions = PXD_RE.findall(acc_path.read_text(errors="replace").upper())
        print(f"Accessions file: {len(accessions)} → {acc_path}")
    else:
        accessions = nordic_accessions()
        acc_path = acc_dir / "all.txt"
        acc_path.write_text("\n".join(accessions) + "\n")
        print(f"Nordic accessions: {len(accessions)} → {acc_path}")

    bigbio = (args.root or default_bigbio()).resolve()
    if not bigbio.is_dir():
        print(f"error: BigBio root not found: {bigbio}", file=sys.stderr)
        return 2

    tools = resolve_sdrf_tools()
    cmd = tools + [
        "audit-corpus",
        "--root", str(bigbio),
        "--accessions", str(acc_path),
        "--local-annotations", str(ROOT / "annotations"),
        "--max-rows", str(args.max_rows),
        "-o", str(args.output),
    ]
    if args.deep:
        cmd.append("--deep")
    if args.limit is not None:
        cmd.extend(["--limit", str(args.limit)])

    print("Running:", " ".join(cmd))
    env = None
    # When invoking via python -m tools, run from sdrf-skills root.
    cwd = None
    if tools[:2] == [sys.executable, "-m"]:
        cwd = str((ROOT.parent / "sdrf-skills").resolve())

    proc = subprocess.run(cmd, cwd=cwd)
    if proc.returncode not in (0, 1):
        return proc.returncode

    # Derive TSV + action status from the JSON report (single audit pass).
    if args.output.is_file() and args.output.suffix.lower() == ".json":
        import json
        from collections import defaultdict
        from datetime import datetime, timezone

        raw = json.loads(args.output.read_text())
        lines = [
            "accession\tin_datasets\tin_sandbox\tsandbox_kind\tlocal_sdrf\t"
            "local_blocked\taction\tseverity\tclasses\tfindings"
        ]
        by_action: dict[str, list[str]] = defaultdict(list)
        for r in raw.get("records", []):
            acc = r.get("accession", "")
            action = r.get("action", "") or "unknown"
            if acc:
                by_action[action].append(acc)
            findings = " | ".join(
                f"{f.get('severity')}:{f.get('code')}:{f.get('summary')}"
                for f in r.get("findings", [])
            ).replace("\t", " ")
            lines.append(
                "\t".join([
                    acc,
                    str(r.get("in_datasets", False)).lower(),
                    str(r.get("in_sandbox", False)).lower(),
                    r.get("sandbox_kind") or "",
                    str(r.get("local_sdrf", False)).lower(),
                    str(r.get("local_blocked", False)).lower(),
                    action,
                    r.get("severity", ""),
                    ",".join(r.get("classes") or []),
                    findings,
                ])
            )
        args.tsv.parent.mkdir(parents=True, exist_ok=True)
        args.tsv.write_text("\n".join(lines) + "\n")
        print(f"TSV: {args.tsv}")

        # Campaign status + per-action queues (full Nordic runs only).
        writing_campaign = args.output.resolve() == (audits_dir / "full.json").resolve()
        if writing_campaign or args.accessions is None:
            write_action_status(
                out_dir,
                by_action,
                source=args.output,
            )
    return proc.returncode


PRIMARY_ACTIONS = ("promote", "review", "fix", "annotate", "inspect", "keep")


def write_action_status(
    out_dir: Path,
    by_action: dict[str, list[str]],
    *,
    source: Path,
) -> None:
    """Write audits/STATUS.md and accessions/by_action/<action>.txt."""
    from datetime import datetime, timezone

    audits = out_dir / "audits"
    queues = out_dir / "accessions" / "by_action"
    audits.mkdir(parents=True, exist_ok=True)
    queues.mkdir(parents=True, exist_ok=True)

    for path in queues.glob("*.txt"):
        path.unlink()

    total = sum(len(v) for v in by_action.values())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    actions_to_write = list(PRIMARY_ACTIONS) + sorted(
        a for a in by_action if a not in PRIMARY_ACTIONS
    )
    for action in actions_to_write:
        ordered = sorted(set(by_action.get(action, [])))
        (queues / f"{action}.txt").write_text("\n".join(ordered) + ("\n" if ordered else ""))

    # Keep a convenience alias for the next FIX batch init path in README.
    fix_alias = out_dir / "accessions" / "fix_queue.txt"
    fix_alias.write_text((queues / "fix.txt").read_text())

    def count(action: str) -> int:
        return len(set(by_action.get(action, [])))

    rows = []
    for action in PRIMARY_ACTIONS:
        n = count(action)
        rows.append(f"| `{action}` | {n} | [`by_action/{action}.txt`](../accessions/by_action/{action}.txt) |")
    others = sorted(a for a in by_action if a not in PRIMARY_ACTIONS)
    for action in others:
        n = count(action)
        rows.append(f"| `{action}` | {n} | [`by_action/{action}.txt`](../accessions/by_action/{action}.txt) |")

    status = (
        f"# Nordic corpus action status\n\n"
        f"_Refreshed {stamp} from `{source.name}` — {total} accessions._\n\n"
        f"| Action | Count | Queue |\n"
        f"|--------|------:|-------|\n"
        + "\n".join(rows)
        + "\n\n"
        f"Primary work queues: **promote** / **review** / **fix** / **annotate** / **inspect**. "
        f"**review** = local SDRF without a current PASS review receipt. "
        f"**keep** is already in BigBio datasets with no major findings.\n"
    )
    status_path = audits / "STATUS.md"
    status_path.write_text(status)
    print(f"Status: {status_path}")
    for action in PRIMARY_ACTIONS:
        print(f"  {action:16} {count(action):5}")
    for action in others:
        print(f"  {action:16} {count(action):5}")


if __name__ == "__main__":
    raise SystemExit(main())
