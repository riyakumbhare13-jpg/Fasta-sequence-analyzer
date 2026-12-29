# Task 02: Database Search and Annotation

## Project Overview
This task involves performing a BLASTN search of a partial 16S rRNA sequence against a curated NCBI reference database, followed by interpretation and annotation of the matching sequences.

## Query Sequence
- Accession: ON394478.1
- Organism: *Escherichia coli* K-12 MG1655
- Gene: 16S ribosomal RNA
- Sequence length: 893 bp

## Database Used
- Database: rRNA_typestrains/16S_ribosomal_RNA
- Description: 16S ribosomal RNA sequences from curated bacterial and archaeal type strains
- Number of sequences: 27,657

## Search Method
BLASTN was used to compare the query sequence against the reference database.

The search parameters and database information are documented in `search_parameters.txt`.

## Files Included
| File | Description |
|---|---|
| `search_parameters.txt` | BLAST search settings and database details |
| `annotation_table.csv` | Selected BLAST hits and alignment statistics |
| `interpretation.md` | Biological interpretation and limitations |
| `query_sequence.fasta` | Original query sequence |
| `blast_results.csv` | Downloaded BLAST hit table |
| `alignments/` | Pairwise alignment report |

## Key Findings
The highest-scoring BLAST match was *Escherichia fergusonii*, with 98.501% sequence identity.

Other highly similar matches included species of *Shigella* and *Escherichia*.

These findings demonstrate the high conservation of 16S rRNA sequences among closely related bacteria.

## Conclusion
The BLAST results demonstrate sequence similarity between the query and multiple closely related bacterial reference sequences. However, partial 16S rRNA sequence similarity alone is insufficient for definitive species-level identification.

## Tools
- NCBI BLASTN
- NCBI 16S ribosomal RNA reference database