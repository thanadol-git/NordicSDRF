#!/usr/bin/env python3
"""Re-audit one Nordic deep batch with a mandatory log under batches/<name>/logs/.

By default work happens on branch ``deep/nordic/<batch>`` so annotation /
STATUS changes can be reviewed and merged later.

Examples::

    python3 scripts/run_nordic_batch.py promote_pilot5
    python3 scripts/run_nordic_batch.py fix_pilot5 --deep
    python3 scripts/run_nordic_batch.py --init fix_pilot6 --from accessions/fix_queue.txt
    python3 scripts/run_nordic_batch.py --list
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NORDIC = ROOT / "deep" / "nordic"
BATCHES = NORDIC / "batches"
PXD_RE = re.compile(r"PXD\d{6}")


def run_git(args: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        check=check,
    )


def list_batches() -> list[str]:
    if not BATCHES.is_dir():
        return []
    return sorted(
        p.name for p in BATCHES.iterdir()
        if p.is_dir() and (p / "accessions.txt").is_file()
    )


def default_branch_name(batch: str) -> str:
    return f"deep/nordic/{batch}"


def current_branch() -> str:
    return run_git(["branch", "--show-current"]).stdout.strip()


def branch_exists(name: str) -> bool:
    proc = run_git(["show-ref", "--verify", "--quiet", f"refs/heads/{name}"], check=False)
    return proc.returncode == 0


def working_tree_dirty() -> bool:
    proc = run_git(["status", "--porcelain"], check=False)
    return bool(proc.stdout.strip())


def ensure_batch_branch(batch: str, branch: str) -> int:
    """Create or switch to the batch branch before re-analysis.

    Returns 0 on success, non-zero on failure.
    """
    cur = current_branch()
    if cur == branch:
        print(f"Branch: {branch} (already checked out)")
        return 0

    if working_tree_dirty():
        print(
            f"error: working tree is dirty; commit/stash before switching to {branch}",
            file=sys.stderr,
        )
        print(f"current branch: {cur or '(detached)'}", file=sys.stderr)
        return 3

    if branch_exists(branch):
        print(f"Branch: switching to existing {branch}")
        proc = run_git(["switch", branch], check=False)
    else:
        print(f"Branch: creating {branch} from {cur or 'HEAD'}")
        proc = run_git(["switch", "-c", branch], check=False)

    if proc.returncode != 0:
        sys.stderr.write(proc.stderr or proc.stdout or "git switch failed\n")
        return proc.returncode or 3

    print(f"Branch: {current_branch()}")
    return 0


def init_batch(name: str, from_path: Path, *, limit: int | None) -> Path:
    """Create batches/<name>/accessions.txt (+ stub STATUS) from an accession list."""
    batch_dir = BATCHES / name
    acc_out = batch_dir / "accessions.txt"
    if acc_out.is_file():
        raise SystemExit(f"error: batch already exists: {acc_out}")

    text = from_path.read_text(errors="replace")
    accessions = PXD_RE.findall(text.upper())
    # Preserve first-seen order
    seen: set[str] = set()
    ordered: list[str] = []
    for a in accessions:
        if a not in seen:
            seen.add(a)
            ordered.append(a)
    if limit is not None:
        ordered = ordered[:limit]
    if not ordered:
        raise SystemExit(f"error: no PXD accessions in {from_path}")

    batch_dir.mkdir(parents=True, exist_ok=False)
    (batch_dir / "logs").mkdir()
    acc_out.write_text("\n".join(ordered) + "\n")
    (batch_dir / "STATUS.md").write_text(
        f"# {name} — status\n\n"
        f"Accessions: `batches/{name}/accessions.txt`  \n"
        f"Branch: `{default_branch_name(name)}`  \n"
        f"Re-audit: `python3 scripts/run_nordic_batch.py {name}`\n\n"
        "## Status\n\n"
        "_Fill after review / contribute._\n\n"
        "## Audit\n\n"
        "_Last batch audit not yet refreshed._\n"
    )
    print(f"Initialized batch {name}: {len(ordered)} accessions → {acc_out}")
    return batch_dir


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
    ap.add_argument(
        "--init",
        metavar="NAME",
        help="Create batches/<NAME> from --from accession list, then re-audit",
    )
    ap.add_argument(
        "--from",
        dest="from_path",
        type=Path,
        help="Accession list for --init (e.g. deep/nordic/accessions/fix_queue.txt)",
    )
    ap.add_argument("--limit", type=int, default=None, help="With --init, take first N PXDs")
    ap.add_argument(
        "--branch",
        default=None,
        help="Git branch to use (default: deep/nordic/<batch>)",
    )
    ap.add_argument(
        "--no-branch",
        action="store_true",
        help="Do not create/switch branch (not recommended for annotation work)",
    )
    args = ap.parse_args()

    if args.list and not args.batch and not args.init:
        names = list_batches()
        if not names:
            print("No batches with accessions.txt under deep/nordic/batches/", file=sys.stderr)
            return 1
        for name in names:
            n = sum(
                1 for line in (BATCHES / name / "accessions.txt").read_text().splitlines()
                if line.strip() and not line.strip().startswith("#")
            )
            print(f"{name}\t{n} accessions\tbranch={default_branch_name(name)}")
        return 0

    if args.init:
        if args.from_path is None:
            print("error: --init requires --from <accession-list>", file=sys.stderr)
            return 2
        from_path = args.from_path
        if not from_path.is_file():
            # Allow paths relative to deep/nordic/
            alt = NORDIC / from_path
            if alt.is_file():
                from_path = alt
            else:
                print(f"error: accession list not found: {args.from_path}", file=sys.stderr)
                return 2
        init_batch(args.init, from_path, limit=args.limit)
        args.batch = args.init

    if not args.batch:
        ap.print_help()
        print("\nBatches:", ", ".join(list_batches()) or "(none)")
        return 2

    batch_dir = BATCHES / args.batch
    acc = batch_dir / "accessions.txt"
    if not acc.is_file():
        print(f"error: missing {acc}", file=sys.stderr)
        print("Available:", ", ".join(list_batches()) or "(none)", file=sys.stderr)
        print(
            "Hint: python3 scripts/run_nordic_batch.py --init NAME --from accessions/fix_queue.txt --limit 5",
            file=sys.stderr,
        )
        return 2

    branch = args.branch or default_branch_name(args.batch)
    if not args.no_branch:
        rc = ensure_batch_branch(args.batch, branch)
        if rc != 0:
            return rc
    else:
        print(f"Branch: skipped (--no-branch); current={current_branch() or '(detached)'}")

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
        f"# branch={current_branch() or '(detached)'}\n"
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

    if not args.no_branch:
        print(
            f"Next: commit on `{current_branch()}`, push, open PR → main when the batch is done."
        )

    return proc.returncode if proc.returncode in (0, 1) else proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
