# PXD054558 SDRF annotation report

## Study
Interaction between Malat1 and miR-499-5p regulates Meis1 expression and function with a net impact on cell proliferation (Fahim et al., Cells 2025, 14(2):125; DOI 10.3390/cells14020125; PMID 39851553; PMC11764005). Europe PMC text-mines PXD from this paper and the Methods state PXD054558, so the link is verified.

## Scope, evidence and decisions
sandbox: 18 rows (18 deposited RAW, label-free, one row each). Deposited = 18 RAW + 3 pdResult (miR-499, si-Malat, si-Mies; search outputs, 6.4-6.8 GB, not opened); every RAW is annotated. Re-derived from the PRIDE FTP listing (ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD054558/) and the PX record.

C166 mouse endothelial cell line (CVCL_6581, verified via Cellosaurus API; CLO:0002097 exists but cell-lines template uses Cellosaurus columns). DMEM high glucose, 10% FBS, 1% pen/strep (stated). Transfection groups from file names: NC (negative control oligo, Qiagen 1027281), miR-499-5p mimic 5 nM, si-Malat1 60 nM, si-Meis1 40 nM. Label-free DDA, trypsin, DTT/IAA, EASY-nLC 1200, Orbitrap Fusion Lumos, HCD 30% NCE, MS1 400-1800, PD 2.4 Sequest HT, 20 ppm / 0.5 Da, carbamidomethyl C fixed; oxidation M, acetyl N-term and K, pyro-carbamidomethyl variable (all from paper prose; the .pdResult files were not read). Templates: ms-proteomics, vertebrates, cell-lines. Validated with parse_sdrf (each template and default) and sdrf_review.py [OK].

## Values left not available / not applicable
organism part, cell type-level detail, developmental stage, strain, sex, disease: not available (not stated for C166 in the paper; cell type "endothelial cell" taken from the paper's "mouse endothelial" description). Passage number and fractionation not stated, so columns omitted.

## Stated vs INFERRED, conflicts
- INFERRED: the suffix _1/_2/_3 is a biological replicate (paper only says at least 2 biological replicates, each with at least 3 technical repeats; n = 3). Could be technical replicates.
- INFERRED: NC1, NC2, NC4 are separate negative-control wells/batches; the paper does not define them, so they are kept as separate source names. Which treatment each NC pairs with is unknown.
- INFERRED: 231121_NC2_1 and 231121_si-Meis_3 (acquired a month later) are re-injections of the same samples as the 231023 files of the same name (technical replicate 2); they may be independent samples.
- 231023_NC2_2 and 231023_si-Meis_2 are absent from the deposit (not annotatable, no file).
- CONFLICT instrument: PX record says TripleTOF 5600 but the files are Thermo .raw; the paper says Orbitrap Fusion Lumos, used here. Not checked against the raw header (shell has no network).
- CONFLICT species: paper says search against a human UniProt database although cells are mouse; flagged, not resolved. Pdresult files would settle it.
- PX modifications list (acetylated, deamidated, iodoacetamide) differs from the paper list; paper used.

## Review status
pending
