
from pathlib import Path
import csv
import json

# ==========================================
# PARAMETERS — change settings here
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

FASTA_FILE = BASE_DIR / "input" / "query_sequence.fasta"
BLAST_FILE = BASE_DIR / "input" / "blast_results.csv"

OUTPUT_DIR = BASE_DIR / "output"
INTERMEDIATE_DIR = OUTPUT_DIR / "intermediate"

TOP_HITS = 10

# ==========================================
# STEP 1: READ AND ANALYSE FASTA
# ==========================================

def analyse_fasta(file_path):
    sequence_parts = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line and not line.startswith(">"):
                sequence_parts.append(line.upper())

    sequence = "".join(sequence_parts)

    if not sequence:
        raise ValueError("No DNA sequence found in FASTA file.")

    counts = {
        base: sequence.count(base)
        for base in sorted(set(sequence))
    }

    gc_count = sequence.count("G") + sequence.count("C")
    gc_percentage = (gc_count / len(sequence)) * 100

    return {
        "sequence_length": len(sequence),
        "gc_percentage": round(gc_percentage, 2),
        "nucleotide_composition": counts
    }


# ==========================================
# STEP 2: PROCESS BLAST RESULTS
# ==========================================

def normalize_column(name):
    return "".join(
        character.lower()
        for character in name
        if character.isalnum()
    )


def process_blast(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        columns = reader.fieldnames

    if not rows or not columns:
        raise ValueError("BLAST CSV is empty or has no headers.")

    normalized = {
        normalize_column(column): column
        for column in columns
    }

    score_column = normalized.get("bitscore")
    evalue_column = normalized.get("evalue")

    if score_column:
        rows.sort(
            key=lambda row: float(row[score_column]),
            reverse=True
        )

    if evalue_column:
        rows.sort(
            key=lambda row: float(row[evalue_column])
        )

    return columns, rows


# ==========================================
# STEP 3: SAVE INTERMEDIATE FILES
# ==========================================

def save_intermediate(stats, columns, blast_rows):
    INTERMEDIATE_DIR.mkdir(parents=True, exist_ok=True)

    stats_file = INTERMEDIATE_DIR / "sequence_stats.json"

    with open(stats_file, "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4)

    blast_file = INTERMEDIATE_DIR / "sorted_blast_hits.csv"

    with open(blast_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(blast_rows)


# ==========================================
# STEP 4: GENERATE FINAL REPORTS
# ==========================================

def generate_reports(stats, columns, blast_rows):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Sequence report
    with open(
        OUTPUT_DIR / "sequence_report.csv",
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Parameter", "Result"])
        writer.writerow(["Sequence length", stats["sequence_length"]])
        writer.writerow(["GC percentage", stats["gc_percentage"]])

        for base, count in stats["nucleotide_composition"].items():
            writer.writerow([f"Count of {base}", count])

    # Top BLAST hits
    annotation_file = OUTPUT_DIR / "annotation_table.csv"

    with open(annotation_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Rank"] + columns
        )
        writer.writeheader()

        for rank, hit in enumerate(blast_rows[:TOP_HITS], start=1):
            writer.writerow({"Rank": rank, **hit})

    # Pipeline summary
    with open(
        OUTPUT_DIR / "pipeline_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("BIOINFORMATICS PIPELINE SUMMARY\n")
        file.write("--------------------------------\n")
        file.write(f"Sequence length: {stats['sequence_length']} bp\n")
        file.write(f"GC percentage: {stats['gc_percentage']}%\n")
        file.write(f"BLAST hits processed: {len(blast_rows)}\n")
        file.write(f"Top hits reported: {min(TOP_HITS, len(blast_rows))}\n")


# ==========================================
# MAIN PIPELINE
# ==========================================

def main():
    print("Starting bioinformatics pipeline...")

    stats = analyse_fasta(FASTA_FILE)
    print("Step 1 complete: FASTA analysis")

    columns, blast_rows = process_blast(BLAST_FILE)
    print("Step 2 complete: BLAST processing")

    save_intermediate(stats, columns, blast_rows)
    print("Step 3 complete: Intermediate files saved")

    generate_reports(stats, columns, blast_rows)
    print("Step 4 complete: Reports generated")

    print("\nPipeline completed successfully!")
    print(f"Output folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()


