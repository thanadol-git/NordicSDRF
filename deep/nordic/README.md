# Nordic deep corpus workspace

Layout for batch re-analysis of Nordic PXDs against BigBio + local `annotations/`.

```
deep/nordic/
  accessions/          # campaign lists
    all.txt            # every Nordic PXD
    deep40.txt         # deep-probe subset
    fix_queue.txt      # alias of by_action/fix.txt
    by_action/         # one list per audit action
  audits/              # full-campaign audit outputs (latest only)
    STATUS.md          # action counts (promote/fix/…)
    full.{json,tsv}
    deep40.{json,tsv}
  batches/<name>/      # one folder per working batch
    accessions.txt     # PXDs in this batch
    STATUS.md          # human status (promote / fix notes)
    audit.{json,tsv}   # last re-audit snapshot
    logs/              # required: every re-run tees here
```

## Corpus action status

From [`audits/full.tsv`](audits/full.tsv) (2623 Nordic accessions). Live copy: [`audits/STATUS.md`](audits/STATUS.md).

| Action | Count | Meaning | Queue |
|--------|------:|---------|-------|
| `promote` | 95 | Local/sandbox SDRF looks ready to contribute | [`by_action/promote.txt`](accessions/by_action/promote.txt) |
| `fix` | 0 | Major findings; repair before promote | [`by_action/fix.txt`](accessions/by_action/fix.txt) |
| `annotate` | 176 | Missing locally and in BigBio | [`by_action/annotate.txt`](accessions/by_action/annotate.txt) |
| `inspect` | 230 | Needs human judgment (blocked notes, return criteria, …) | [`by_action/inspect.txt`](accessions/by_action/inspect.txt) |
| `keep` | 2064 | Already in `datasets/` without major findings | [`by_action/keep.txt`](accessions/by_action/keep.txt) |
| `delete_sandbox` | 58 | Leftover / empty sandbox (cleanup) | [`by_action/delete_sandbox.txt`](accessions/by_action/delete_sandbox.txt) |

`fix` is currently empty after demoting `biolrep_all_ones` to advisory; those PXDs moved into **promote**. Refresh counts with a full audit:

```bash
python3 scripts/audit_nordic_corpus.py
```

## Re-run / start a batch (branch + logs required)

Each batch runs on git branch `deep/nordic/<batch>` so annotation and STATUS
changes can be reviewed and merged to `main` later.

```bash
# List batches + their branches
python3 scripts/run_nordic_batch.py --list

# Next promote slice (preferred while fix==0)
python3 scripts/run_nordic_batch.py --init promote_pilot6 \
  --from deep/nordic/accessions/by_action/promote.txt --limit 5

# Or next annotate / inspect slice
python3 scripts/run_nordic_batch.py --init annotate_pilot1 \
  --from deep/nordic/accessions/by_action/annotate.txt --limit 5

# Re-audit an existing batch (switches/creates deep/nordic/<name>)
python3 scripts/run_nordic_batch.py promote_pilot5
python3 scripts/run_nordic_batch.py fix_pilot5 --deep

# Escape hatch only
python3 scripts/run_nordic_batch.py fix_pilot5 --no-branch
```

Writes:

- checks out / creates `deep/nordic/<batch>` (refuses if the tree is dirty)
- `batches/<name>/logs/reaudit_<timestamp>.log` (includes branch name)
- `batches/<name>/audit.json` + `audit.tsv`
- refreshes the **Audit** section in `STATUS.md` when present

When the batch is done: commit on that branch → push → PR into `main`.

## Full Nordic audit

```bash
python3 scripts/audit_nordic_corpus.py
python3 scripts/audit_nordic_corpus.py --deep --limit 40
```

Outputs land in `audits/` and refresh `audits/STATUS.md` plus `accessions/by_action/*.txt`.

## Current batches

- Promote: [`batches/promote_pilot5/STATUS.md`](batches/promote_pilot5/STATUS.md)
- Fix (historical pilot): [`batches/fix_pilot5/STATUS.md`](batches/fix_pilot5/STATUS.md)
