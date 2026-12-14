#!/usr/bin/env python3
"""Re-audit one Nordic deep batch with a mandatory log under batches/<name>/logs/.

Examples::

    python3 scripts/run_nordic_batch.py promote_pilot5
    python3 scripts/run_nordic_batch.py fix_pilot5 --deep
    python3 scripts/run_nordic_batch.py promote_pilot5 --list
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NORDIC = ROOT / "deep" / "nordic"
BATCHES = NORDIC / "batches"


def list_batches() -> list[str]:
    if not BATCHES.is_dir():
        return []
    return sorted(
        p.name for p in BATCHES.iterdir()
        if p.is_dir() and (p / "accessions.txt").is_file()
    )


def summarize_audit(audit_json: Path) -> str:
    raw = json.loads(audit_json.read_text())
    lines = [
        f"_Refreshed {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}_",
        "",
        "| PXD | action | severity | findings |",
        "|-----|--------|----------|----------|",
    ]
    for r in raw.get("records", []):
        findings = "; ".join(
            f"{f.get('severity')}:{f.get('code')}"
            for f in r.get("findings", [])[:4]
        ) or "—"
        lines.append(
            f"| {r.get('accession', '')} | `{r.get('action', '')}` | "
            f"{r.get('severity', '')} | {findings} |"
        )
    lines.append("")
    return "\n".join(lines)


def refresh_status_audit_section(status_md: Path, audit_json: Path) -> None:
    if not status_md.is_file() or not audit_json.is_file():
        return
    text = status_md.read_text()
    marker = "## Audit"
    body = summarize_audit(audit_json)
    if marker in text:
        head = text.split(marker, 1)[0].rstrip()
        text = f"{head}\n\n{marker}\n\n{body}"
    else:
        text = text.rstrip() + f"\n\n{marker}\n\n{body}"
    status_md.write_text(text if text.endswith("\n") else text + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "batch",
        nargs="?",
        help="Batch folder name under deep/nordic/batches/",
    )
    ap.add_argument("--list", action="store_true", help="List batches with accessions.txt")
    ap.add_argument("--deep", action="store_true", help="Pass --deep to audit-corpus")
    ap.add_argument("--root", type=Path, default=None, help="BigBio checkout")
    args = ap.parse_args()

    if args.list or not args.batch:
        names = list_batches()
        if not names:
            print("No batches with accessions.txt under deep/nordic/batches/", file=sys.stderr)
            return 1
        for name in names:
            n = sum(
                1 for line in (BATCHES / name / "accessions.txt").read_text().splitlines()
                if line.strip() and not line.strip().startswith("#")
            )
            print(f"{name}\t{n} accessions")
        if not args.batch:
            return 0

    batch_dir = BATCHES / args.batch
    acc = batch_dir / "accessions.txt"
    if not acc.is_file():
        print(f"error: missing {acc}", file=sys.stderr)
        print("Available:", ", ".join(list_batches()) or "(none)", file=sys.stderr)
        return 2

    logs = batch_dir / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log_path = logs / f"reaudit_{stamp}.log"
    out_json = batch_dir / "audit.json"
    out_tsv = batch_dir / "audit.tsv"

    cmd = [
        sys.executable,
        str(ROOT / "scripts" / "audit_nordic_corpus.py"),
        "--accessions", str(acc),
        "-o", str(out_json),
        "--tsv", str(out_tsv),
    ]
    if args.deep:
        cmd.append("--deep")
    if args.root is not None:
        cmd.extend(["--root", str(args.root)])

    header = (
        f"# batch={args.batch}\n"
        f"# started={stamp}\n"
        f"# cmd={' '.join(cmd)}\n\n"
    )
    print(f"Batch: {args.batch}")
    print(f"Log:   {log_path}")
    print(f"Out:   {out_json}")

    with log_path.open("w") as logf:
        logf.write(header)
        logf.flush()
        proc = subprocess.run(
            cmd,
            cwd=str(ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        logf.write(proc.stdout or "")
        if proc.stdout:
            sys.stdout.write(proc.stdout)
        logf.write(f"\n# exit={proc.returncode}\n")

    if out_json.is_file():
        refresh_status_audit_section(batch_dir / "STATUS.md", out_json)
        print(f"STATUS audit section refreshed: {batch_dir / 'STATUS.md'}")

    return proc.returncode if proc.returncode in (0, 1) else proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
