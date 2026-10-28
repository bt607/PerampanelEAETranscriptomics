#SlideShow Five

seq = "gcatgacgttattacgactctgtgtggcgtctgctgggg"#--------------------

seqlen = len(seq)

# set i to 0, 3, 6, 9, ..., 36
for i in range(0, seqlen, 3):
    # extract the codon as a string
    codon = seq[i:i + 3]
    print(codon)

print("Number of Met. amino-acids", seq.count("atg"))

seq = "gcatgacgttattacgactctgtgtggcgtctgctgggg"#--------------------

def inFrameMet(seq):
    seqlen = len(seq)
    count = 0
    for i in range(0,seqlen,3):
        codon = seq[i:i+3]
        if codon.upper() == "ATG":
            count = count + 1
    return count

print("Number of Met. amino-acids", inFrameMet(seq))

input_seq = "catgacgttattacgactctgtgtggcgtctgctgggg"#---------------

def complement(nuc):
    nucleotides = 'ACGT'
    complements = 'TGCA'
    i = nucleotides.find(nuc)
    comp = complements[i]
    return comp

def reverseComplement(seq):
    newseq = ""
    for nuc in seq:
        newseq = complement(nuc) + newseq
    return newseq

print("Reverse complement:", reverseComplement(input_seq))

input_seq = "catgacgttattacgactctgtgtggcgtctgctgggg"#---------------

def complement(nuc):
    nucleotides = 'ACGT'
    complements = 'TGCA'
    i = nucleotides.find(nuc)
    if i >= 0:
        comp = complements[i]
    else:
        comp = nuc
    return comp

def reverseComplement(seq):
    seq = seq.upper()
    newseq = ""
    for nuc in seq:
        newseq = complement(nuc) + newseq
    return newseq

print("Reverse complement:", reverseComplement(input_seq))