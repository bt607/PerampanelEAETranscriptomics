#SlideShow Six

input_seq = input("Type your codon: ")#---------------------------------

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

import sys#-------------------------------------------------------------
input_seq = sys.argv[1]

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

# change this if your file has a different name or path-----------------
filename = "/path/to/your/file.txt" #(Linux, MAC)
filename = "\\path\\to\\your\\file.txt" #(Windows)


with open(filename, "r") as f:
    lines = f.readlines()
    input_seq = "".join(lines)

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