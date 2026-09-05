#Exercise 1.5

#Definition of Variables
dna_sequence = 'GCAGTAGTAGCGATCGATCGATGATCAGTCGATCATGCTAGCTAGCTAGCTTCAGTGGATCGGTAAGCCTAGCTAGCTGGATCGGATGGCTGAGTGCGATGC'

#---------------------------------------------------------
#Reversing the Sequence
reverse_sequence = dna_sequence.lower() [::-1]

#Function to determine the reverse nucleotide complement for both upper and lower case nucleotides
def complement(reverse_sequence):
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
    return comp

#For Statement to combine reverse nucleotide complements from complement(reverse_sequence) function
reverse_complement = ''

for comp in reverse_sequence:
    complement(reverse_sequence)
    reverse_complement = reverse_complement + comp

#----------------------------------------------------------
#Output results
print("The reverse complement of the DNA sequence is:", reverse_complement)