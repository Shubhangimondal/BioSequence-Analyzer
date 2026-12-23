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


def calculate_gc_content(A,C,G,T):
    gc_content=(G+C)/(A+C+G+T)*100
    return gc_content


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

    else:
        print("Invalid DNA sequence!")


main()