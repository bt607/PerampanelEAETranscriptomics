#SlideShow Four

# The input DNA sequence------------------------------------------------
seq = 'atggcatgacgttattacgactctgtgtggcgtctgctggg'

# Remove the initial Met codon if it is there
if seq.startswith('atg'):
    print("Sequence without initial Met:",seq[3:])
else:
    print("Sequence (no initial Met):",seq)

# The input DNA sequence-------------------------------------------------
seq = 'atggcatgacgttattacgactctgtgtggcgtctgctggg'

# Remove the initial Met codon if it is there
if seq.startswith('atg'):
    initMet = True
    newseq = seq[3:]
else:
    initMet = False
    newseq = seq

# Output the results
print("Original sequence:",seq)
print("Sequence starts with Met:",initMet)
print("Sequence without initial Met:",newseq)

# Determine the complementary nucleotide----------------------------------
def complement(nuc):
    if nuc == 'A':
        comp = 'T'
    if nuc == 'T':
        comp = 'A'
    if nuc == 'C':
        comp = 'G'
    if nuc == 'G':
        comp = 'C'
    return comp

# Use the complement function
print("The complement of A is",complement('A'))
print("The complement of T is",complement('T'))
print("The complement of C is",complement('C'))
print("The complement of G is",complement('G'))

# Determine the complementary nucleotide-----------------------------------
def complement(nuc):
    if nuc == 'A':
        comp = 'T'
    if nuc == 'T':
        comp = 'A'
    if nuc == 'C':
        comp = 'G'
    if nuc == 'G':
        comp = 'C'
    return comp

# Use the complement function
print("The complement of A is",complement('A'))
print("The complement of T is",complement('T'))
print("The complement of C is",complement('C'))
print("The complement of G is",complement('G'))

# Print the numbers 0 through 4---------------------------------------------
for i in range(0,5):
    print(i)

# Print the nucleotides in seq
seq = 'ATGGCAT'
for nuc in seq:
    print(nuc)

# Input to program---------------------------------------------------------
seq = 'AGTAGTTCGCGTAGCTAGCTAGCTATGCG'

# Examine each symbol in seq and count the A's
count = 0
for nuc in seq:
    if nuc == 'A':
        count = count + 1

# Output the result
print("Sequence",seq,"contains",count,"A symbols")

# Examine each symbol in seq and count the A's----------------------------
def countAs(seq):
    count = 0
    for nuc in seq:
        if nuc == 'A':
            count = count + 1
    return count

# Input to program
inseq = 'AGTAGTTCGCGTAGCTAGCTAGCTATGCG'

# Compute count
aCount = countAs(inseq)

# Output the result
print("Sequence",inseq,"contains",aCount,"A symbols")

# Examine each symbol in seq and count those that match sym--------------
def countSym(seq,sym):
    count = 0
    for nuc in seq:
        if nuc == sym:
            count = count + 1
    return count

# Input to program
inseq = 'AGTAGTTCGCGTAGCTAGCTAGCTATGCG'

# Compute count
aCount = countSym(inseq,'A')

# Output the result
print("Sequence",inseq,"contains",aCount,"A symbols")