
import csv
import sys
from pathlib import Path
from collections import Counter

# Project folder
project_folder = Path(__file__).resolve().parent

# Find FASTA file
if len(sys.argv) > 1:
    fasta_file = Path(sys.argv[1])

    if not fasta_file.is_absolute():
        fasta_file = project_folder / fasta_file
else:
    search_folders = [
        project_folder / "data",
        project_folder
    ]

    fasta_files = []

    for folder in search_folders:
        if folder.exists():
            for pattern in ["*.fasta", "*.fasta.txt", "*.fa", "*.fna"]:
                fasta_files.extend(folder.glob(pattern))

    if not fasta_files:
        print("ERROR: No FASTA file found!")
        print("Please check the data folder.")
        sys.exit(1)

    fasta_file = sorted(fasta_files)[0]

if not fasta_file.is_file():
    print("ERROR: FASTA file does not exist:", fasta_file)
    sys.exit(1)

print("Input file:", fasta_file.name)

# Read FASTA file
sequences = []
header = None
sequence_parts = []

with open(fasta_file, "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):
            if header is not None:
                sequences.append((header, "".join(sequence_parts)))

            header = line[1:]
            sequence_parts = []

        else:
            if header is None:
                raise ValueError("Invalid FASTA format!")

            sequence_parts.append(line)

if header is not None:
    sequences.append((header, "".join(sequence_parts)))

if not sequences:
    print("ERROR: No sequences found!")
    sys.exit(1)

# Analyze sequences
results = []

for header, seq in sequences:
    seq = seq.upper()
    counts = Counter(seq)

    A = counts["A"]
    T = counts["T"]
    G = counts["G"]
    C = counts["C"]
    N = counts["N"]

    length = len(seq)
    valid_bases = A + T + G + C

    gc_content = (
        (G + C) / valid_bases * 100
        if valid_bases > 0 else 0
    )

    results.append({
        "Sequence_ID": header,
        "Length_bp": length,
        "A_count": A,
        "T_count": T,
        "G_count": G,
        "C_count": C,
        "N_count": N,
        "Other_count": length - valid_bases - N,
        "GC_content_percent": round(gc_content, 2)
    })

# Save report
output_file = project_folder / "sequence_report.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

# Display results
print("\n========== FASTA ANALYSIS ==========")
print("Total sequences:", len(results))

for result in results:
    print("\nSequence ID:", result["Sequence_ID"])

    for key, value in result.items():
        if key != "Sequence_ID":
            print(f"{key}: {value}")

print("\n====================================")
print("Analysis completed successfully!")
print("Report saved at:", output_file)
