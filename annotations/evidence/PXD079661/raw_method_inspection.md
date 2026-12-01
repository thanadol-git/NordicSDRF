# PXD079661 RAW method inspection

Source: [deposited Cortex-CTL06-16741.d.zip](https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/06/PXD079661/Cortex-CTL06-16741.d.zip), accession-bound PRIDE RAW file, 2,322,458,415 bytes. HTTP byte range `-131072` returned `206 Partial Content` with 131,072 bytes on 2026-12-01. The ZIP central directory and method members were decoded from that range; the full archive was not downloaded.

Embedded entries:

- `Cortex-CTL 06-16741.d/HyStarMetadata.xml` identifies Bruker nanoElute and Bruker OTOF MS modules.
- `Cortex-CTL 06-16741.d/LG Proteomics Method Nano 2025_16741.m/microTOFQImpacTemAcquisition.method` contains a `0.5` minute segment with `Mode_ScanMode=0` and a subsequent segment ending at `107` minutes with `Mode_ScanMode=4`.
- The method also contains `MSMSAuto_PreCursorIonCount=15`, `MSMSAuto_ExclusionActive=1`, and `MSMS_AcquisitionControl_Dynamic_Active=1`; it lists many other method settings, including inactive options. These fields alone do not prove which acquisition category the numeric `Mode_ScanMode=4` selects. A vendor mode mapping or independently readable spectra are still needed before setting DDA/DIA.

This verifies the instrument setup for the inspected RAW file only. It does not establish that all 90 RAW files used the same method.
