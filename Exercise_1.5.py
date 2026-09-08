#Exercise 1.5

#Definition of Variables
dna_sequence = 'GCAGTAGTAGCGATCGATCGATGATCAGTCGATCATGCTAGCTAGCTAGCTTCAGTGGATCGGTAAGCCTAGCTAGCTGGATCGGATGGCTGAGTGCGATGC'

#---------------------------------------------------------
#Reversing the Sequence
reverse_sequence = dna_sequence[::-1]

#Function to determine the reverse nucleotide complement for both upper and lower case nucleotides
def complement(reverse_sequence):
    reverse_complement = ""

    for nuc in reverse_sequence:
        if nuc == 'A':
            comp = 'T'
        elif nuc == 'T':
            comp = 'A'
        elif nuc == 'C':
            comp = 'G'
        elif nuc == 'G':
            comp = 'C'
        elif nuc == 'a':
            comp = 't'
        elif nuc == 't':
            comp = 'a'
        elif nuc == 'c':
            comp = 'g'
        elif nuc == 'g':
            comp = 'c'
        else:
            comp = nuc

        reverse_complement = reverse_complement + comp

    return reverse_complement

#----------------------------------------------------------
#Output results
print("The DNA sequence is:", dna_sequence)
print("The reverse of the sequence is:", reverse_sequence)
print("The reverse complement of the DNA sequence is:", complement(reverse_sequence))