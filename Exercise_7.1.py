#Exercise 7.1
from MyNucStuff import *
from codon_table import *
import sys

if len(sys.argv) < 3:
    print("Require codon table and DNA sequence on command-line.")
    sys.exit(1)

codons = codon_table()
codons.read(sys.argv[1])

sequence = DNAseq()
sequence.read(sys.argv[2])

rvrseComp = DNAseq(sequence.reverseComplement())

#Initial Codon Status (Forward & Reverse)------------------------------
if codons.startswith_init(sequence):
    print("Initial codon (forward) is a translation start codon")
else:
    print("Initial codon (forward) is not a translation start codon")

if codons.startswith_init(rvrseComp):
    print("Initial codon (reverse) is a translation start codon")
else:
    print("Initial codon (reverse) is not a translation start codon")

print() #(Extra)----

#Sequence Translation (Forward & Reverse--------------------------------
for frame in (1,2,3):
    print("Frame",frame,"(forward):",codons.translate(sequence, frame))

print() #(Extra)----

for frame in (1,2,3):
    print("Frame", frame,"(reverse):",codons.translate(rvrseComp, frame))