# 🧬 BioSequence Analyzer

A Python-based bioinformatics tool for DNA sequence validation and basic sequence analysis. This project performs nucleotide analysis, DNA strand operations, transcription and translation.

## 🚀 Features

The BioSequence Analyzer includes the following features:

- **DNA Sequence Validation:** Checks whether a DNA sequence contains only valid nucleotides (A, T, G, C).
- **Nucleotide Counting:** Counts the occurrence of each nucleotide (A, T, G, C).
- **GC Content Calculation:** Calculates the percentage of Guanine and Cytosine in a DNA sequence.
- **Complementary Strand:** Generates the complementary DNA sequence.
- **Reverse Complement:** Generates the reverse complementary DNA strand.
- **Transcription:** Converts a DNA coding sequence into an RNA sequence by replacing Thymine (T) with Uracil (U).
- **Translation:** Converts RNA codons into their corresponding amino acids using the standard genetic code.
- **Sequence Statistics:** Provides sequence length, nucleotide counts, GC content and AT content.

## 🛠️ Technologies Used

- Python 3
- Dictionaries
- Loops and Conditional Statements
- String Manipulation
- Functions

## 📂 Project Structure

```text
BioSequence-Analyzer/
│
├── main.py
└── README.md
```

## ⚙️ Installation and Usage

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd BioSequence-Analyzer
```

3. Run the Python program:

```bash
python main.py
```

4. Enter a DNA sequence when prompted.

## 🧪 Example

**Input:**

```text
ATGGCTTTT
```

**Expected analysis:**

```text
A: 1
T: 5
G: 2
C: 1

GC Content: 33.33%

Complement: TACCGAAAA

Reverse Complement: AAAAGCCAT

Transcribed RNA: AUGGCUUUU

Protein: ['Methionine', 'Alanine', 'Phenylalanine']
```

*Note: Output formatting may vary slightly depending on the program version.*

## 🧬 Biological Concepts

This project demonstrates fundamental molecular biology concepts:

- DNA nucleotide composition
- Complementary base pairing
- DNA strand orientation
- Transcription (DNA to RNA)
- Translation (RNA to amino acids)
- Genetic code and codons

## 🎯 Project Objective

The objective of this project is to apply Python programming concepts to basic bioinformatics problems and develop an understanding of computational approaches used in biological sequence analysis.

## 👩‍💻 Author

**Shubhangi Mondal**

B.Tech Bioinformatics Student

---

*This is an academic and learning-oriented project developed to explore the intersection of programming and molecular biology.*
