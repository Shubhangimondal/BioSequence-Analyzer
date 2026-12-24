def validate_dna(seq):
    for base in seq:
        if base not in "ACGT":
            print("Invalid base found:", base)
            return False

    return True


def count_nucleotides(seq):
    A = 0
    T = 0
    G = 0
    C = 0

    for i in range(len(seq)):
        if seq[i] == 'A':
            A += 1
        elif seq[i] == 'T':
            T += 1
        elif seq[i] == 'G':
            G += 1
        elif seq[i] == 'C':
            C += 1

    return A, T, G, C


def calculate_gc_content(A,T,G,C):
    gc_content=(G+C)/(A+C+G+T)*100
    return gc_content


def complement(seq):
    comp = ''
    for base in seq:
        if base == 'A':
            comp += 'T'
        elif base == 'T':
            comp += 'A'
        elif base == 'G':
            comp += 'C'
        elif base == 'C':
            comp += 'G'

    return comp


def reverse_compement(seq):
    rcom=''
    rev=seq[::-1]
    for base in rev:
        if base == 'A':
            rcom += 'T'
        if base == 'T':
            rcom += 'A'
        if base == 'G':
            rcom += 'C'
        if base == 'C':
            rcom += 'G'

    return rcom


def transcribe(seq):
    rna=''
    i=0
    for base in seq:
        if base == 'T':
            rna += 'U'
        else:
            rna += seq[i]
        i=i+1
    return rna


def translate (rev):
    protein = []
    codon_table = {
    # Phenylalanine
    "UUU": "Phenylalanine",
    "UUC": "Phenylalanine",

    # Leucine
    "UUA": "Leucine",
    "UUG": "Leucine",
    "CUU": "Leucine",
    "CUC": "Leucine",
    "CUA": "Leucine",
    "CUG": "Leucine",

    # Isoleucine
    "AUU": "Isoleucine",
    "AUC": "Isoleucine",
    "AUA": "Isoleucine",

    # Methionine (Start)
    "AUG": "Methionine",

    # Valine
    "GUU": "Valine",
    "GUC": "Valine",
    "GUA": "Valine",
    "GUG": "Valine",

    # Serine
    "UCU": "Serine",
    "UCC": "Serine",
    "UCA": "Serine",
    "UCG": "Serine",
    "AGU": "Serine",
    "AGC": "Serine",

    # Proline
    "CCU": "Proline",
    "CCC": "Proline",
    "CCA": "Proline",
    "CCG": "Proline",

    # Threonine
    "ACU": "Threonine",
    "ACC": "Threonine",
    "ACA": "Threonine",
    "ACG": "Threonine",

    # Alanine
    "GCU": "Alanine",
    "GCC": "Alanine",
    "GCA": "Alanine",
    "GCG": "Alanine",

    # Tyrosine
    "UAU": "Tyrosine",
    "UAC": "Tyrosine",

    # Histidine
    "CAU": "Histidine",
    "CAC": "Histidine",

    # Glutamine
    "CAA": "Glutamine",
    "CAG": "Glutamine",

    # Asparagine
    "AAU": "Asparagine",
    "AAC": "Asparagine",

    # Lysine
    "AAA": "Lysine",
    "AAG": "Lysine",

    # Aspartic acid
    "GAU": "Aspartic acid",
    "GAC": "Aspartic acid",

    # Glutamic acid
    "GAA": "Glutamic acid",
    "GAG": "Glutamic acid",

    # Cysteine
    "UGU": "Cysteine",
    "UGC": "Cysteine",

    # Tryptophan
    "UGG": "Tryptophan",

    # Arginine
    "CGU": "Arginine",
    "CGC": "Arginine",
    "CGA": "Arginine",
    "CGG": "Arginine",
    "AGA": "Arginine",
    "AGG": "Arginine",

    # Glycine
    "GGU": "Glycine",
    "GGC": "Glycine",
    "GGA": "Glycine",
    "GGG": "Glycine",

    # Stop codons
    "UAA": "STOP",
    "UAG": "STOP",
    "UGA": "STOP"
    }

    for i in range(0, len(rev),3):
        codon=rev[i:i+3]
        codon_name=codon_table.get(codon)
        print(codon," = ",codon_name)
        if codon_name == "STOP":
            break
        protein.append(codon_name)
    return protein


def sequence_statistics(seq):
    print("Total sequence length:", len(seq))
    A, T, G, C = count_nucleotides(seq)
    gc_content = calculate_gc_content(A, T, G, C)
    at_content= (A+T)/(A+T+G+C)*100
    print("A:", A)
    print("T:", T)
    print("G:", G)
    print("C:", C)
    print("GC Content:", gc_content, "%")
    print("AT Content:", at_content, "%")


def main():
    seq = input("Enter a DNA sequence: ")
    seq = seq.upper()

    if validate_dna(seq)==True:

        A, T, G, C = count_nucleotides(seq)

        gc_content = calculate_gc_content(A, T, G, C)

        print("A:", A)
        print("T:", T)
        print("G:", G)
        print("C:", C)
        print("GC Content:", gc_content, "%")
        comp_seq = complement(seq)
        print("Complement:", comp_seq)
        reverse_comp_seq = reverse_compement(comp_seq)
        print("Reverse Complement:", reverse_comp_seq)
        tran_seq = transcribe(seq)
        print("Transcribe:", tran_seq)
        translate(tran_seq)
        sequence_statistics(seq)

    else:
        print("Invalid DNA sequence!")


main()
