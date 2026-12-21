
import csv
import sys
from pathlib import Path
from collections import Counter

# Folder location
data_folder = Path(r"C:\Users\Riya\OneDrive\Desktop\fasta-sequence-analyzer\data")
output_folder = data_folder.parent / "output"

# Select FASTA file
if len(sys.argv) > 1:
    fasta_file = Path(sys.argv[1])
    if not fasta_file.is_absolute():
        fasta_file = data_folder / fasta_file
else:
    fasta_files = list(data_folder.glob("*.fasta*"))
    if not fasta_files:
        print("No FASTA file found!")
        sys.exit(1)
    fasta_file = fasta_files[0]

if not fasta_file.is_file():
    print("File not found:", fasta_file)
    sys.exit(1)

# Read FASTA file
sequences = []
header = None
sequence_parts = []

with open(fasta_file, "r") as file:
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
                raise ValueError("Invalid FASTA format")
            sequence_parts.append(line)

if header is not None:
    sequences.append((header, "".join(sequence_parts)))

if not sequences:
    raise ValueError("No sequences found!")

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
        if valid_bases else 0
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

# Save CSV report
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "sequence_report.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Analysis completed successfully!")
print("Total sequences:", len(results))
print("Report saved at:", output_file)

import csv
from pathlib import Path
from collections import Counter

# 1. Define folder paths
data_folder = Path(
    r"C:\Users\Riya\OneDrive\Desktop\fasta-sequence-analyzer\data"
)

output_folder = data_folder.parent / "output"

# 2. Find FASTA file (.fasta or .fasta.txt)
fasta_files = list(data_folder.glob("*.fasta*"))

if not fasta_files:
    print("ERROR: No FASTA file found!")
    raise SystemExit

fasta_file = fasta_files[0]

print("Input file:", fasta_file.name)

# 3. Read and parse FASTA file
sequences = []
header = None
sequence_parts = []

with open(fasta_file, "r") as file:

    for line in file:

        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):

            if header is not None:
                sequences.append(
                    (header, "".join(sequence_parts))
                )

            header = line[1:]
            sequence_parts = []

        else:

            if header is None:
                raise ValueError("Invalid FASTA format!")

            sequence_parts.append(line)

# Store final sequence
if header is not None:
    sequences.append(
        (header, "".join(sequence_parts))
    )

if not sequences:
    raise ValueError("No sequences found in file!")

# 4. Analyze each sequence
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

    result = {
        "Sequence_ID": header,
        "Length_bp": length,
        "A_count": A,
        "T_count": T,
        "G_count": G,
        "C_count": C,
        "N_count": N,
        "Other_count": length - valid_bases - N,
        "GC_content_percent": round(gc_content, 2)
    }

    results.append(result)

# 5. Create output folder
output_folder.mkdir(parents=True, exist_ok=True)

# 6. Save results in CSV
output_file = output_folder / "sequence_report.csv"

with open(output_file, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

# 7. Display results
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
