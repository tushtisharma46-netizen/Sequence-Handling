

# Step 1: Import required module
import csv
import argparse

# Step 2: Accept FASTA file location from the user

parser = argparse.ArgumentParser(
    description="Analyse DNA sequences from a FASTA file"
)

parser.add_argument(
    "fasta_file",
    help="Path to the FASTA file"
)

args = parser.parse_args()

fasta_file = args.fasta_file

# Step 3: Read FASTA file
try:
    with open(fasta_file, "r") as file:
        content = file.read()

except FileNotFoundError:
    parser.error(f"FASTA file not found: {fasta_file}")


# Step 4: Create FASTA parser
def parse_fasta(content):

    sequences = {}
    header = None
    sequence = []

    for line in content.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):

            if header is not None:
                sequences[header] = "".join(sequence)

            header = line[1:]
            sequence = []

        else:

            if header is None:
                raise ValueError(
                    "Sequence found before FASTA header"
                )

            sequence.append(line.upper())

    # Save the last sequence
    if header is not None:
        sequences[header] = "".join(sequence)

    return sequences


# Step 5: Parse the FASTA file
parsed_sequences = parse_fasta(content)


# Step 6: Create sequence analysis function
def analyse_sequence(sequence):

    sequence_length = len(sequence)

    a_count = sequence.count("A")
    t_count = sequence.count("T")
    g_count = sequence.count("G")
    c_count = sequence.count("C")

    valid_bases = a_count + t_count + g_count + c_count

    other_bases = sequence_length - valid_bases

    if valid_bases > 0:

        gc_content = (
            (g_count + c_count) / valid_bases
        ) * 100

        a_percentage = (a_count / valid_bases) * 100
        t_percentage = (t_count / valid_bases) * 100
        g_percentage = (g_count / valid_bases) * 100
        c_percentage = (c_count / valid_bases) * 100

    else:

        gc_content = 0
        a_percentage = 0
        t_percentage = 0
        g_percentage = 0
        c_percentage = 0

    return {
        "Length": sequence_length,
        "A": a_count,
        "T": t_count,
        "G": g_count,
        "C": c_count,
        "Other": other_bases,
        "A%": round(a_percentage, 2),
        "T%": round(t_percentage, 2),
        "G%": round(g_percentage, 2),
        "C%": round(c_percentage, 2),
        "GC%": round(gc_content, 2)
    }


# Step 7: Analyse all sequences
print("\nSEQUENCE ANALYSIS REPORT")

for header, sequence in parsed_sequences.items():

    results = analyse_sequence(sequence)

    print("\nSequence:", header)

    for property, value in results.items():
        print(property, ":", value)


# Step 8: Export results to CSV
fieldnames = [
    "Header", "Length", "A", "T", "G", "C",
    "Other", "A%", "T%", "G%", "C%", "GC%"
]

with open("sequence_analysis_results.csv", "w", newline="") as csvfile:

    writer = csv.DictWriter(
        csvfile,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for header, sequence in parsed_sequences.items():

        results = analyse_sequence(sequence)
        results["Header"] = header

        writer.writerow(results)

print("\nCSV report successfully created!")
