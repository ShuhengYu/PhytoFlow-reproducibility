# Archived test fixture from 81f9b8e, Tables S7 to S10 only. Use Additional file 1 for the submission.

## Table S7. Comparison of family reporting with TBtools-II row selection and independent summarization

| Family | Selected | All zero | Untested | At 1 | At 2 | Restored |
| --- | --- | --- | --- | --- | --- | --- |
| BnaWRKY | 291 | 46 | 92 | 65/8 | 38/3 | 65/8 |
| BraWRKY | 150 | 46 | 93 | 0/0 | 0/0 | 0/0 |
| AtWRKY | 72 | 9 | 13 | 37/1 | 28/0 | 37/1 |
| AtNAC | 114 | 31 | 47 | 44/9 | 33/8 | 44/9 |

Entries at each absolute log2 fold change cutoff give higher/lower counts at adjusted P below 0.05. The untested column includes all-zero profiles. These are repeated summaries of fixed fits. The 627 records are family memberships across datasets. We supplied gene counts for the zero-profile check and did not compare heatmap intensities.

For each set we ran the installed TBtools-II TableRowManipulator twice with exact identifiers, once per table. An independent Python summary of its output supplied the comparison values. The PhytoFlow 0.5.2 linked report was rendered three times per family. We checked the fill color of each of 1,881 bars in the exported SVG files against the expected status and direction in input order. On returning to the initial threshold, each of the four PNGs was byte-identical to the first export. For the five pairs in Table 2, we supplied identical gene sets to TBtools-II GetOverlapSets and the PhytoFlow Venn renderer. We verified TBtools-II memberships against set arithmetic and read the three displayed counts from each PhytoFlow plot. Left-only, right-only and shared counts in table order were 2007/3411/13482, 501/1518/14988, 88/162/169, 141/5/116 and 55/389/8815. The Java adapter and driver are in scripts/compare. The installed binary is identified by its SHA-256 digest in docs/review_v0.5.2/comparison.json.

## Table S8. Transcript interval agreement with gffread 0.12.7

| Reference | Conversion | PhytoFlow | With exon | CDS fallback | Equal |
| --- | --- | --- | --- | --- | --- |
| Darmor-bzh v10 | Standard | 108190 | 59458 | 48732 | 108190 |
| Darmor-bzh v10 | Forced | 108190 | 108190 | 0 | 108190 |
| Chiifu v4.1 | Standard | 83470 | 83470 | 0 | 83470 |
| Chiifu v4.1 | Forced | 83470 | 83470 | 0 | 83470 |

We converted the original annotations with gffread -T and repeated the conversion with --force-exons added. The fourth column gives the number of transcript IDs with at least one exon row in the gffread GTF. For transcripts without exon rows we compared their CDS intervals, retaining their CDS-only status. The last column counts matches between sorted interval lists after this fallback, including contig and strand. No extra transcript IDs occurred in either conversion. These comparisons assess consistency of representation. They cannot establish the biological accuracy of transcript boundaries.

## Table S9. Sensitivity of Arabidopsis WRKY candidate pairs to MAFFT threading

| Setting | Run | Columns | Pairs | Valid | Median Ka/Ks |
| --- | --- | --- | --- | --- | --- |
| One thread | 1 to 3 | 2859 | 50 | 27 | 0.290132 |
| Four threads | 1 | 2771 | 52 | 30 | 0.336255 |
| Four threads | 2 | 2815 | 48 | 27 | 0.317449 |
| Four threads | 3 | 2762 | 50 | 27 | 0.308919 |
| Serial refinement | 1 to 3 | 2767 | 52 | 30 | 0.310512 |

The two historical runs in Table S5 had identical input FASTA hashes. Each repeat used --auto with --thread 1 or --thread 4. Serial refinement used --thread 4 --threadit 0. Settings were interleaved across three rounds. We checked all ungapped sequences and compared SHA-256 digests of the alignments and sorted pair sets. A pooled row denotes three identical results within that setting. The fifth column gives the number of pairs with reportable ratios. We verified the pair selection and the reportable ratios against both historical tables before summarizing new alignments. These runs quantify sensitivity and do not replace the historical results.

## Table S10. Reprocessing from the paired reads in Table S1

| Crop | Route | Fit | Archived | Replay | Lost | Gained | Reversed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B. napus | Salmon | DESeq2 | 15,489 | 15,489 | 0 | 0 | 0 |
| B. napus | Salmon | edgeR | 16,506 | 16,506 | 0 | 0 | 0 |
| B. napus | HISAT2 | DESeq2 | 16,893 | 16,893 | 0 | 0 | 0 |
| B. rapa | Salmon | DESeq2 | 257 | 257 | 0 | 0 | 0 |
| B. rapa | Salmon | edgeR | 121 | 121 | 0 | 0 | 0 |
| B. rapa | HISAT2 | DESeq2 | 331 | 331 | 0 | 0 | 0 |

The archived column gives the number of genes meeting both cutoffs in the version 0.5.1 refits. Lost and gained refer to membership relative to that column. The last column counts changes in direction among genes called in both analyses. The last three columns compare each fit with its own replay, whereas Table 2 compares analytical choices.

Using the 0.5.2 RNA worker on the original Linux host, we created four empty job directories and disabled resume. Each job read six paired libraries, ran fastp, rebuilt the reference index and quantified expression. The HISAT2 route included featureCounts. The two Salmon fits per crop used the same newly generated scaled TPM counts. The additional edgeR fit used the same R script as the primary analysis.

All 24 compressed input files matched the archived 16-character SHA-256 prefixes. The four count matrices and six full differential expression tables matched the full SHA-256 digests of their respective refits. We also checked each column against the corresponding library by gene identifier. No count differed. The comparison concerns these tables on one host. It does not establish cross-platform or bitwise reproducibility of intermediate files.

