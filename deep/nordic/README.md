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

## Re-run a batch (logs required)

```bash
# Cheap re-audit (default)
python3 scripts/run_nordic_batch.py promote_pilot5

# Deep probe
python3 scripts/run_nordic_batch.py promote_pilot5 --deep

# Fix pilot
python3 scripts/run_nordic_batch.py fix_pilot5 --deep
```

Writes:

- `batches/<name>/logs/reaudit_<timestamp>.log`
- `batches/<name>/audit.json` + `audit.tsv`
- refreshes the **Audit** section in `STATUS.md` when present

## Full Nordic audit

```bash
python3 scripts/audit_nordic_corpus.py
python3 scripts/audit_nordic_corpus.py --deep --limit 40
```

Outputs land in `audits/` by default.

## Current promote batch

See [`batches/promote_pilot5/STATUS.md`](batches/promote_pilot5/STATUS.md).
