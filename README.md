## Sequence Handling: DNA Sequence Analysis

## Project Overview

This project is a Python-based bioinformatics tool designed to read DNA sequences from FASTA files and calculate their basic sequence properties.

The script automatically parses FASTA files, analyses nucleotide composition, and generates a sequence analysis report in the terminal. It also exports the results into a CSV file for further use.

## Features

- Reads DNA sequences from FASTA files.
- Automatically parses FASTA headers and nucleotide sequences.
- Supports multiple sequences in a single FASTA file.
- Calculates sequence length.
- Counts Adenine (A), Thymine (T), Guanine (G), and Cytosine (C).
- Calculates individual nucleotide percentages.
- Calculates GC content.
- Counts other characters, including ambiguous nucleotide symbols.
- Exports analysis results into a CSV file.

## Technologies Used

- Python 3
- CSV module
- Argparse module

## Dataset

The project uses a publicly available human mitochondrial genome sequence.

- **Organism:** *Homo sapiens*
- **Accession:** CP139510.1
- **Sequence type:** Complete mitochondrial genome
- **Sequence length:** 16,570 bp

## How to Run

1. Clone or download this repository.
2. Open the project folder in the terminal.
3. Make sure Python 3 is installed.
4. Run the following command:

```bash
python3 sequence_analysis.py data/human_mitochondrial_genome.fasta
```

5. The analysis report will appear in the terminal.
6. A CSV file named `sequence_analysis_results.csv` will be generated in the current working directory.

To analyse another FASTA file, provide its file path as the command-line argument.

For example:

```bash
python3 sequence_analysis.py data/test_sequence.fasta
```

## Output

The analysis reports:

- Sequence length (bp)
- A, T, G and C nucleotide counts
- Individual nucleotide percentages
- GC content percentage
- Other nucleotide character counts

### Example Output

The following results were obtained when analysing the human mitochondrial genome (CP139510.1):

| Parameter | Result |
|---|---:|
| Sequence Length | 16,570 bp |
| Adenine (A) | 5,118 |
| Thymine (T) | 4,094 |
| Guanine (G) | 2,175 |
| Cytosine (C) | 5,183 |
| Other Characters | 0 |
| GC Content | 44.41% |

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

It provides an introduction to computational analysis of biological sequence data through a reusable command-line program.