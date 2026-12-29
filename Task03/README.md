# Task 03 – Scripted Analysis Pipeline

This folder contains the end-to-end bioinformatics analysis pipeline.

# Task 03 – Scripted Analysis Pipeline

## Overview
This project combines FASTA sequence analysis and BLAST result processing into one automated Python pipeline.

## Input files
- `input/query_sequence.fasta` – DNA query sequence.
- `input/blast_results.csv` – Previously downloaded BLAST results.

## Analysis steps
1. Reads and analyses the FASTA sequence.
2. Calculates sequence length, GC percentage and nucleotide composition.
3. Processes and sorts BLAST results.
4. Saves intermediate files.
5. Generates final reports.

## Requirements
- Python 3
- No external Python packages required.

## How to run

Open a terminal inside the Task03 folder and run:

```bash
python pipeline.py
```

## Output files

The pipeline generates:

- `output/sequence_report.csv`
- `output/annotation_table.csv`
- `output/pipeline_summary.txt`
- `output/intermediate/sequence_stats.json`
- `output/intermediate/sorted_blast_hits.csv`

## Reproducibility
All input files are included in the repository. The pipeline uses relative file paths and configurable parameters at the top of `pipeline.py`.

## Note
BLAST results are processed from the saved CSV file. The pipeline does not perform a new online BLAST search.
