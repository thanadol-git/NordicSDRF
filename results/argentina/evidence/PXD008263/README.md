# PXD008263 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD008263), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD008263/files), and the [published study](https://doi.org/10.3389/fmicb.2018.01189). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The experiment compares *Bradyrhizobium diazoefficiens* grown with D-mannitol (HMY-Mtl) or L-arabinose (HMY-Ara). The project protocol states three independent cultures per condition, with membrane-enriched and cytoplasmic protein fractions. It records trypsin digestion, 10 ppm/0.05 Da search tolerances, fixed carbamidomethylation and variable methionine oxidation. PRIDE deposits twelve RAW files named `JPG05.raw` through `JPG16.raw`.

The project record, RAW names, and accessible article text do not link JPG codes to the two carbon sources or two cellular fractions. A tested generated mzTab header contained generic run metadata but no condition key. The 2 × 2 × 3 design alone cannot assign the twelve runs. The depositor's run-to-carbon-source/fraction key is required before an SDRF can accurately set factors or organism parts.

The first 32 KiB of each of the twelve accession-matched RAW files was subsequently read from the public PRIDE Globus mirror. Every header explicitly identifies `FULL MS / DD-MS² (TOPN)` and the `120 MIN Top15.meth` method; source URLs and header SHA-256 values are in `raw_method_excerpt.json`. Acquisition mode is therefore verified for all runs. The missing biological assignment remains the blocker, and no SDRF was built from filename order.
