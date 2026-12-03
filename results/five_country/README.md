# Armenia, Lithuania, North Macedonia, Bulgaria, and Serbia batch

The [batch queue](batch_2026-12-02.tsv) starts from the five curated country/city manifests on the prior `codex/mongolia-next-batch` branch. On 2026-12-02, each accession was rechecked against its PRIDE v2 project record and all pages of its deposited file list. `deposited_raw_entries` counts PRIDE RAW category entries, excluding `.wiff.scan` sidecars; an archive such as `.zip` or `.7z` counts as one entry because its internal acquisition count is not known from the listing. The older `results/<country>/<city>_in_corpus.txt` lists supplied the `in_corpus` state.

Current PRIDE keyword searches for all five country names and their scoped cities found no additional verified country-affiliated PXDs. A newly returned Lithuania search hit, PXD070769, is from Portugal; PXD010041 is from the United Kingdom. North Macedonia records use the older `Macedonia` country label but have Skopje affiliations.

## Country false positives

The previous Sofia search matched [Reina Sofía Hospital in Spain](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD007810), [Reina Sofia Hospital in Spain](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD074635), [Sofias Avenue in Greece](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD019574), [Vas. Sofias Avenue in Greece](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD074544), and [Via S. Sofia in Italy](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD029558) ([second Italian project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD036728)). The one verified Bulgarian affiliation is PXD037630, already in the corpus.

[PXD071940](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD071940) has `countries: [Armenia]` in PRIDE, but both deposited contributor affiliations are at the University of Southern California. It is marked `excluded` pending independent Armenian affiliation evidence. No other Armenia-linked accession was confirmed by the current search.
