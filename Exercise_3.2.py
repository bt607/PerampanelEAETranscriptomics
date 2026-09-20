#Exercise 3.2

import sys
dna_sequence = sys.argv[1]

# Function for Option One (Dictionary)---------------------------------
def reverse_complement(sequence):
    reverse_sequence = sequence[::-1]
    reverse_complement = ''

    complement = {"A" : "T", "C" : "G", "G" : "C", "T" : "A", "a" : "t", "c" : "g", "g" : "c", "t" : "a"}

    for nucleotide in reverse_sequence:
        reverse_complement += complement[nucleotide]
    return reverse_complement

#Function for Option Two (Lists)--------------------------------------
def reverse_comp2(sequence):
    reverse_seq = sequence[::-1]
    reverse_comp = ''

    nucleotide = ["A","C","G","T","a","c","g","t"]
    complement = ["T","G","C","A","t","g","c","a"]

    for nuc in reverse_seq:
        for i in range(len(nucleotide)):
            if nuc == nucleotide[i]:
                reverse_comp += complement[i]
    return reverse_comp

#Function for Option Three (Strings)-----------------------------------
def reverse_comp3(sequence):
    reverse_seqnce = sequence[::-1]
    reverse_comple = ''

    nucleotides = 'ATGCatgc'
    complements = 'TACGtacg'

    for nuc in reverse_seqnce:
        i = nucleotides.find(nuc)
        reverse_comple += complements[i]
    return reverse_comple

#Output results-------------------------------------------------------
print("Part One Results:", reverse_complement(dna_sequence))
print("Part Two Results:", reverse_comp2(dna_sequence))
print("Part Three Results:", reverse_comp3(dna_sequence))