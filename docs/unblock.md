# Unblocking blocked PXDs

Forward annotation queues skip `annotations/<PXD>.BLOCKED.md`. Unblocking is a
separate pass: re-screen public evidence, then route the outcome.

## Decision tree

Every unblock attempt ends in exactly one state:

| Outcome | When | Local | Upstream (`bigbio/sdrf-annotated-datasets`) |
|---------|------|-------|-----------------------------------------------|
| **Full unblock** | Sample/channel map recovered for the stated scope; no invention | `<PXD>.sdrf.tsv` + report; **delete** `*.BLOCKED.md` | **`datasets/{PXD}/`** only after **`review-gate` pass** |
| **Sandbox** | Partial deposit (mapped arm only) **or** full RAW with honest placeholders / review not yet passable | Keep `.sdrf.tsv` + report; document excluded arms (`BLOCKED:` / arm `*.BLOCKED.md`) | **`sandbox/{PXD}/`** + `BRIEF.md` + `BLOCKED:` note |
| **Still blocked** | No new public evidence | Sharpen `annotations/<PXD>.BLOCKED.md` (“Exact unblock requirement”) | **No PR**; author-outreach list |

Rules (align with `sdrf-skills` contribute / annotate):

- Never PR unresolved channel or sample→file maps to `datasets/`.
- Prefer **sandbox first**, then promote with `git mv` after the gate passes.
- Do not open `datasets/` PRs marked “review pending”.
- Partial accessions: state coverage in `BRIEF.md`; use a descriptive filename
  (`…-lfq.sdrf.tsv`) when a production-grade subset later moves to `datasets/`.

## Tracker tools

```bash
# Rebuild tables/blocked.tsv + annotations/BLOCKED.md (reason tags + scores)
python3 scripts/blocked_inventory.py

# Next N blocked PXDs by recoverability (Sweden example)
python3 scripts/daily_queue.py sweden --mode unblock --limit 5

# Status / corpus skip includes datasets/ ∪ sandbox/
python3 scripts/update_status.py --no-pride --corpus local
```

## Agent skill

From a checkout that has Nordic annotations (or any `*.BLOCKED.md`):

```text
/sdrf-skills:sdrf-unblock PXD0xxxxx
```

Orchestrates re-screen → annotate/validate/review → contribute to
`datasets/` or `sandbox/`, or rewrite the block note.

## Author outreach

PXDs tagged `author_needed` / `supplement_paywall` in `tables/blocked.tsv` are
not good public re-screen fodder. Keep them on a separate outreach list (use
`tables/authorship_people.tsv` for contacts). Do not mix with unblock queues.
