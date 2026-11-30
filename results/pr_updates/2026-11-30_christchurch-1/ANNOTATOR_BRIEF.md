# christchurch-1 annotator brief (one PXD per agent)

**Branch:** `christchurch-1`  
**Queue:** `results/queue/2026-11-30_christchurch-1.txt`  
**City:** New Zealand / Christchurch (University of Canterbury)

You annotate ONE Christchurch PRIDE dataset with an SDRF for the NordicSDRF campaign.

## Paths (this machine)

- NordicSDRF: `/home/thanadol/Documents/GitHub/NordicSDRF`
- sdrf-skills: `/home/thanadol/Documents/GitHub/sdrf-skills`
- Skill: `/home/thanadol/Documents/GitHub/sdrf-skills/skills/sdrf-annotate/SKILL.md`
- Tools: `/home/thanadol/Documents/GitHub/sdrf-skills/.venv/bin/sdrf-tools` and `parse_sdrf`
- Put `SDRF_SKILLS_ROOT=/home/thanadol/Documents/GitHub/sdrf-skills` and prepend that `.venv/bin` to `PATH`

## Deliverables (only these; no git commands)

In `/home/thanadol/Documents/GitHub/NordicSDRF/annotations/`:

1. Annotatable → `<PXD>.sdrf.tsv` + `<PXD>.report.md` (Review status: pending)
2. Not annotatable → `<PXD>.BLOCKED.md` only (do not edit shared `BLOCKED.md`)

Private scratch: `/home/thanadol/Documents/GitHub/sdrf-skills/scratchpad/<PXD>/` (never share across PXDs).

## Status (pick one)

- `annotated` — every run mapped from STATED evidence; validates
- `sandbox` — validates but material INFERRED / unresolved
- `blocked` — no defensible SDRF
- `duplicate` — byte-identical data elsewhere (say so in BLOCKED.md)

## Validate

```bash
parse_sdrf validate-sdrf -s /home/thanadol/Documents/GitHub/NordicSDRF/annotations/<PXD>.sdrf.tsv --use_ols_cache_only
```

Add `-t <template>` for each declared template. Fix every ERROR. Factor columns last.

## Final reply (exactly this shape)

Line 1: `<PXD>\t<status>\t<short note ≤110 chars>`  
Line 2: rows × cols, templates, validation result  
Lines 3–6: hardest review attacks + paper/DOI/PMCID used

## Unattended

`SDRF_UNATTENDED=1`. Do not ask questions. Prefer reserved words over invented values.
