#Exercise 2.1

#Definition of Variables
primer = "TTGAGTAGACGCGTCTACTCAA"
primer_2 = "TTGAGTAGACGTCGTCTACTCAA"
primer_3 = "ATATATATATATATAT"
primer_4 = "ATCTATATATATGTAT"

#----------------------------------------------------
#Function to determine nucleotide complements
def complement(nuc):
    nucleotides = 'ATGCatgc'
    complements = 'TACGtacg'
    i = nucleotides.find(nuc)

    if i >=0:
        comp = complements[i]
    else:
        comp = nuc

    return comp

#Function to determine if primer is a palindrome
def palindrome_status(sequence):
    palindrome = True

    for i in range(0, len(sequence) // 2):
        corresponding_nuc = len(sequence) - i - 1

        if sequence[i] != complement(sequence[corresponding_nuc]):
            palindrome = False
            break

    return palindrome

#----------------------------------------------------
#Output Results
print("PCR primer one is a reverse complement palindrome", palindrome_status(primer))
print("PCR primer two is a reverse complement palindrome", palindrome_status(primer_2))
print("PCR primer three is a reverse complement palindrome", palindrome_status(primer_3))
print("PCR primer four is a reverse complement palindrome", palindrome_status(primer_4))