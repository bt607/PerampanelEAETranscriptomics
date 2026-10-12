#Exercise 6.1

from MyNucStuff import *
from codon_table import *
import sys

#Reading Parameter Files------------------------------------------------
if len(sys.argv) < 3:
    print("Require codon table and DNA sequence on command-line.")
    sys.exit(1)

table = read_codons_from_filename(sys.argv[1])
seq = read_seq_from_filename(sys.argv[2])

#Initial Codon Status (Forward)------------------------------------------
if is_init(table,seq[:3]):
    print("Initial codon (forward) is a translation start codon")
else:
    print("Initial codon (forward) is not a translation start codon")

#Initial Codon Status (Reverse)------------------------------------------
if is_init(table,reverseComplement(seq)[:3]):
    print("Initial codon (reverse) is a translation start codon")
else:
    print("Initial codon (reverse) is not a translation start codon")

print() #(Extra)----

#Sequence Translation (Forward)-------------------------------------------
for frame in (1,2,3):
    print("Frame",frame,"(forward):",translate(table,seq,frame))

print() #(Extra)----

#Sequence Translation (Reverse)-------------------------------------------
for frame in (1,2,3):
    print("Frame", frame,"(reverse):",translate(table,reverseComplement(seq),frame))