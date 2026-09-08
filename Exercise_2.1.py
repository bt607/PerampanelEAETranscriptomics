#Exercise 2.1

#Definition of Variables
primer = "TTGAGTAGACGCGTCTACTCAA"
primer_2 = "TTGAGTAGACGTCGTCTACTCAA"
primer_3 = "ATATATATATATATAT"
primer_4 = "ATCTATATATATGTAT"

#Reversing the sequence --> Change btw primers here!!
reverse_sequence = primer[::-1]

#Function to determine nucleotide complements
def complement(nuc):
    nucleotides = 'ATGCatgc'
    complements = 'TACGtacg'
    i = nucleotides.find(nuc)
    if i>=0:
        comp = complements[i]
    else:
        comp = nuc
    return comp

#Function to determine reverse complement sequence
def reverse_seq_complement(sequence):
    newseq = ''
    for nuc in sequence:
        newseq = complement(nuc) + newseq
    return newseq

#Function to determine if reverse complement sequence is a palindrome
#Trying to cut the reverse comp sequence in half and see if it would bond with each other -- issue if it's an odd number sequence


#Output Results
print("The reverse complement sequence is:", reverse_seq_complement(str(reverse_sequence)))

#True, True, True, False