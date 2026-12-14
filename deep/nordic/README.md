# Nordic deep corpus workspace

Layout for batch re-analysis of Nordic PXDs against BigBio + local `annotations/`.

```
deep/nordic/
  accessions/          # campaign lists
    all.txt            # every Nordic PXD
    deep40.txt         # deep-probe subset
    fix_queue.txt      # remaining FIX action from full audit
  audits/              # full-campaign audit outputs (latest only)
    full.{json,tsv}
    deep40.{json,tsv}
  batches/<name>/      # one folder per working batch
    accessions.txt     # PXDs in this batch
    STATUS.md          # human status (promote / fix notes)
    audit.{json,tsv}   # last re-audit snapshot
    logs/              # required: every re-run tees here
```

## Re-run / start a batch (branch + logs required)

Each batch runs on git branch `deep/nordic/<batch>` so annotation and STATUS
changes can be reviewed and merged to `main` later.

```bash
# List batches + their branches
python3 scripts/run_nordic_batch.py --list

# Start the next batch from the FIX queue (creates folder + branch + re-audit)
python3 scripts/run_nordic_batch.py --init fix_pilot6 \
  --from deep/nordic/accessions/fix_queue.txt --limit 5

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

Outputs land in `audits/` by default.

## Current promote batch

See [`batches/promote_pilot5/STATUS.md`](batches/promote_pilot5/STATUS.md).
