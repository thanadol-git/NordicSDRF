# PXD077759 RAW method inspection

Source: [deposited MS93-7976.d.zip](https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD077759/MS93-7976.d.zip), accession-bound PRIDE RAW file, 2,474,976,897 bytes. HTTP byte range `-131072` returned `206 Partial Content` with 131,072 bytes on 2026-12-01. The ZIP central directory and method member were decoded from that range; the full archive was not downloaded.

The embedded `MS93-7976.d/HamzaNewWash_7976.m/microTOFQImpacTemAcquisition.method` starts with `<fileinfo type="ImpacTEM Method" appname="Bruker otofControl" appversion="6.2.1.3" ...>`. Its three time segments end at 0.05, 0.25, and 140 minutes and use `Mode_ScanMode` values 4, 0, and 4, respectively. It includes automatic precursor selection and exclusion settings, but the numeric mode code has not been mapped to an authoritative DDA/DIA designation.

This embedded method conflicts with the accession's `timsTOF` instrument field. It establishes the inspected archive's method identity only; it does not prove that all 80 RAW files use the same acquisition method. The filename groups encode 20 healthy (`H`) and 60 multiple sclerosis (`MS`) cases, matching the project summary, but they do not distinguish RRMS, PPMS, and SPMS at the file level.
