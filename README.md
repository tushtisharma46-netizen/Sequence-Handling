# Sequence Handling: DNA Sequence Analysis

## Project Overview

This project is a Python-based bioinformatics tool that reads DNA sequences from a FASTA file and calculates their basic sequence properties.

The script automatically parses FASTA files and generates a sequence analysis report in both the terminal and a CSV file.

## Features

- Reads DNA sequences from FASTA files.
- Parses sequence headers and nucleotide data automatically.
- Calculates sequence length.
- Counts Adenine (A), Thymine (T), Guanine (G), and Cytosine (C).
- Calculates individual nucleotide percentages.
- Calculates GC content.
- Identifies other or ambiguous nucleotide characters.
- Exports results into a CSV file.

## Technologies Used

- Python 3
- CSV module
- Argparse module

## Dataset

The project uses a publicly available human mitochondrial genome sequence.

- Organism: Homo sapiens
- Accession: CP139510.1
- Sequence type: Complete mitochondrial genome
- Sequence length: 16,570 bp

## How to Run

1. Clone or download this repository.
2. Open the project folder in the terminal.
3. Make sure Python 3 is installed.
4. Run the following command:

```bash
python3 sequence_analysis.py data/human_mitochondrial_genome.fasta
```

5. The analysis report will appear in the terminal.
6. A CSV file named `sequence_analysis_results.csv` will be generated automatically.

## Output

The analysis reports:

- Sequence length
- A, T, G and C nucleotide counts
- Individual nucleotide percentages
- GC content percentage
- Other nucleotide counts

## Project Structure

```text
Sequence-Handling/
│
├── data/
│   ├── human_mitochondrial_genome.fasta
│   └── test_sequence.fasta
│
├── sequence_analysis.py
├── sequence_analysis_results.csv
└── README.md
```

## Conclusion

This project demonstrates basic DNA sequence handling using Python, including FASTA parsing, nucleotide composition analysis, GC content calculation, and CSV report generation.