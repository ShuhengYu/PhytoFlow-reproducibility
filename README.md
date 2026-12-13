# PhytoFlow reproducibility archive

**Shuheng Yu and Xiaoming Song** · North China University of Science and Technology

**R3 · 13 December 2026** · [Development repository](https://github.com/ShuhengYu/PhytoFlow)

[Download the R3 archive](https://github.com/ShuhengYu/PhytoFlow-reproducibility/archive/refs/tags/r3.zip) · [Checksums](SHA256SUMS.txt) · [Source guide](PhytoFlow/README.md) · [Data provenance](DATA_NOTES.txt)

## Quick check for reviewers

Download the archive above. Extract it to a writable local folder and open a terminal in the folder containing `check_artifacts.py`. Use Python 3.10 or later. No GitHub account, third-party Python packages, desktop application or network connection is required after download.

```sh
python -I -S check_artifacts.py
```

Use `python3` if needed. The script checks the three SHA-256 digests, extracts both ZIP files in a temporary directory and recomputes the five intersections, unions and Jaccard indices in Table 2 from the fitted effect tables. It checks these values against the CSV independently of the expected values in the statistical package. The first row should give **13,482 shared genes, 18,900 in the union and J = 0.7133**. The two checks supplied with the files then verify their internal manifests, the other comparison statistics and the four family summaries in Tables 3 and S7. Success ends with `All three files and five CSV comparisons passed.`

## Files

| File | Contents | Further checks |
| --- | --- | --- |
| [Additional_file_2.zip](Additional_file_2.zip) | Software, synthetic demonstrations, selected tests and verification records | Extract and follow the enclosed README for the two demonstrations and regeneration of five plots. |
| [Additional_file_3.zip](Additional_file_3.zip) | Derived numerical results, selected counts, reference resources and statistical replay code | Extract and follow ReviewData/README.txt for optional refits with R. The full replay additionally needs ten public GEO files or a verified local cache. |
| [Additional_file_4.csv](Additional_file_4.csv) | Three main tables and thirteen supplementary table blocks, 607 data cells | Import as UTF-8 text to retain identifiers and the printed precision of the numbers. |

The three numbered files are byte-for-byte copies of the R3 attachments. The [PhytoFlow directory](PhytoFlow/) also presents the complete contents of Additional file 2 as browsable source. The statistical check uses the ZIP copies. The article and supplementary PDF are separate submission files. The historical S7–S10 text in the source tree is a test fixture.

## Version map

* Primary analysis code, 0.5.1, [8934496](https://github.com/ShuhengYu/PhytoFlow/tree/893449649015bf774f271a90630ff6d743a48bb0), in `PhytoFlow/primary_051`.
* The refreshed 0.5.2 desktop packages use [81f9b8e](https://github.com/ShuhengYu/PhytoFlow/tree/81f9b8ee3b6dc933838c7287a08cf75a7dd469b9). The original 0.5.2 tag predates that build.
* The four-platform retest used [4770e03](https://github.com/ShuhengYu/PhytoFlow/tree/4770e0354b81521969d3c616f72b711909c29e08). See the [Table S11 evidence](PhytoFlow/records/Desktop_verification.md).

The offline checks start from fitted results and fixed family selections. They do not repeat alignment, model fitting, family discovery or external software comparisons. Crop identifiers were replaced consistently within each species. The files exclude raw reads, complete reference assemblies, original annotations, original GEO counts and external executables.

## Attribution and reuse

The [MIT license](PhytoFlow/LICENSE) applies to PhytoFlow code, including the check script. See the [software notices](PhytoFlow/THIRD_PARTY_LICENSES.md). The authors provide derived tables and measurements for verification. No blanket software license is assigned to the data. The modified GO mapping is under CC BY 4.0 and the two Pfam profiles are under CC0 1.0. See [data credits, transformations and terms](DATA_NOTES.txt). Retain source attributions when sharing.

When citing the archive, include both authors, the archive title, version R3, year and the exact revision or archival identifier.
