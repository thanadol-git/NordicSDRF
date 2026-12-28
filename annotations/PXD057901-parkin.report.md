# PXD057901-parkin: Parkin-dependence diGly ubiquitylome (CCCP_Parkin)

- SDRF: `annotations/PXD057901-parkin.sdrf.tsv` (144 rows x 54 columns, 48 RAW files, 12 sources); sha256 `2a45655f541ff4e5eb3b1bfb3333a5fe6754219e147b4eb976c27a51bc1d3324`
- Templates: ms-proteomics v2.0.0 (as bundled in sdrf-pipelines, same as other siblings of this batch), human v1.1.0, cell-lines v1.1.0
- Design: HeLa penta KO, triple SILAC L Parkin-expressing + CCCP / M control (Exp1) or DMSO (Exp2-4) / H Parkin-negative + CCCP, 4 experiments x 12 fractions (48 RAW). Factors: genotype, treatment.
- Review status: REVIEW_PENDING_EXTERNAL (producer only; an independent sdrf-adversarial-review follows; not approved, not committed).

## Sample groups (factor values -> sources)

- not available | DMSO: 3 source(s)
- not available | control: 1 source(s)
- penta KO + Parkin | CCCP: 4 source(s)
- penta KO | CCCP: 4 source(s)

## File mapping

- RAW names are the entries of the deposited zip archive (central directory read by HTTP range request); every entry is claimed once per SILAC channel.
- Channel map: from the authors' RAW names (L-/M-/H- tokens), cross-checked with the MaxQuant experiment names, labelMods (light | Arg6;Lys4 | Arg10;Lys8) and, where they disagree, with the RAW header original paths. No channel was filled from a pattern.

## Validation

- `annotations/PXD057901-parkin.validation.txt`: parse_sdrf validate-sdrf per template and on the union: warnings only (missing comment[technical replicate]; ontology checks unavailable in this environment); sdrf-tools structure OK; rules no finding; reconcile: every value agrees with the record; schema-check valid; manifest-coverage complete.
- sdrf-tools check exits 1 only for UNIMOD:108 Nethylmaleimide and UNIMOD:121 GG, which its OLS lookup cannot resolve; OLS4 returns exactly these labels (tool false positive, recorded in limitations).
- parse_sdrf convert-openms: SUCCESS (warnings only).

## Not available values

- characteristics[culture medium]
- characteristics[genotype]
- characteristics[passage number]
- characteristics[sample storage temperature]
- factor value[genotype]

## Open items / limitations

- No publication is linked in PRIDE (doi empty, references []) and Europe PMC / web searches (2026-12-28) found no article or preprint with this title; every design value therefore comes from the PRIDE protocols, the deposited MaxQuant/Skyline files and the authors' RAW file names.
- Cell line identity HeLa S3 penta KO (CVCL_C2VN) is inferred: run names say only "HELA5KO"/"HeLa5KO"; the only HeLa line with five autophagy-receptor knockouts in Cellosaurus is CVCL_C2VN (CALCOCO2/NBR1/OPTN/SQSTM1/TAX1BP1 KO, the Lazarou penta KO used with mCherry-Parkin in mitophagy work). Donor age/sex/ancestry/disease follow Cellosaurus (inherited from HeLa).
- CCCP treatment length "3-5h" in run names is read as the authors' file-safe spelling of 3.5 h but is not written into any column; CCCP concentration (10 uM) appears only in TAK-243 run names and is not encoded.
- Culture medium, passage number and storage temperature are not stated anywhere in the deposit: not available.
- comment[technical replicate] is omitted: each fraction was injected once as far as the deposit shows; no re-injections exist in the file lists.
- sdrf-tools check reports UNIMOD:108 (Nethylmaleimide) and UNIMOD:121 (GG) as hallucinated because its OLS lookup does not resolve UNIMOD; OLS4 /api/ontologies/unimod/terms?obo_id=UNIMOD:108 and UNIMOD:121 return exactly these labels, and MaxQuant mqpar names them NEM (C) and GlyGly (K).
- Ontology validation in parse_sdrf is unavailable here (OLS extras not installed); structural validation only.
- Parkin arm medium channel: genotype not available (see claim); "Ctr" (Exp1) and "DMSO" (Exp2-4) are kept as separate treatment values because the deposit does not say they are the same.
- Parkin arm Parkin construct (mCherry-tagged or not) is not stated; run names say "HELA5KO" without "mChPrkn", so the genotype is written "penta KO + Parkin" without a tag.

## Evidence and provenance

- Manifest `annotations/PXD057901-parkin.evidence.json` (186 claims, 16 sources); provenance `annotations/PXD057901-parkin.provenance.json` (annotate entry, producer).
