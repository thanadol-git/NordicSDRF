# PXD002313 sandbox source mapping

This directory records source evidence for all seven deposited Agilent `.d.zip` raw archives. It is **not a reviewed SDRF contribution**.

The seven names in `raw_archive_map.tsv` match the accession-bound PRIDE `files.json`. Each ZIP central directory was read by HTTP byte range, followed by small embedded `sample_info.xml` and `Worklist.xml` members. Their sizes and SHA-256 digests are recorded in `zip_metadata_index.json`. No mass spectra were downloaded. The table records the vendor sample name, acquisition time, original data path, method, and gel context when explicitly named by that path or method. The project record and the [publication](https://www.gavinpublishers.com/article/view/identification-of-posttranslational-modifications-of-plasmodium-yoeliiglyceraldehyde3phosphate-dehydrogenase-by-mass-spectrometry) describe the organism and experiment.

The embedded metadata does **not** link any of the seven runs to a specific GAPDH band, subcellular fraction, or one of the two biological samples. Those fields remain `not mapped`. The data paths suggest 1D or 2D gel processing for some runs, but do not establish the missing biological mapping. An SDRF that asserts those assignments would be unsupported, so no SDRF was created for this accession.
