#SlideShow Fourteen

import sys#-------------------------------------------------------------
filename = sys.argv[1]
file_handle = open(filename)

import Bio.SeqIO
seq_records = Bio.SeqIO.parse(file_handle, "swiss")

import gzip
file_handle = gzip.open(filename)

import urllib.request
file_handle = urllib.request.urlopen(url)

import math
x = math.sqrt(y)

import sys#------------------------------------------------------------
import MyNucStuff

seqfilename = sys.argv[1]

seq   = MyNucStuff.read_seq_from_filename(seqfilename)
cseq  = MyNucStuff.complement(seq)
rcseq = MyNucStuff.reverseComplement(seq)

print("   Sequence:",seq)
print(" C sequence:",cseq)
print("RC sequence:",rcseq)

def read_seq_from_filename(seq_filename):#IN MYNUCSTUFF.PY-----------
    seq_file = open(seq_filename)
    dna_seq = ''.join(seq_file.read().split())
    dna_seq = dna_seq.upper()
    seq_file.close()
    return dna_seq

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}

def complement(seq):
    return ''.join(map(compl_dict.get,seq))

def revseq(seq):
    return ''.join(reversed(seq))

def reverseComplement(seq):
    return complement(revseq(seq))

import sys#-------------------------------------------------------------
from MyNucStuff import read_seq_from_filename
from MyNucStuff import complement
from MyNucStuff import reverseComplement

seqfilename = sys.argv[1]

seq   = read_seq_from_filename(seqfilename)
cseq  = complement(seq)
rcseq = reverseComplement(seq)

print("   Sequence:",seq)
print(" C sequence:",cseq)
print("RC sequence:",rcseq)

import sys#----------------------------------------------------------------
from MyNucStuff import *

seqfilename = sys.argv[1]

seq   = read_seq_from_filename(seqfilename)
cseq  = complement(seq)
rcseq = reverseComplement(seq)

print("   Sequence:",seq)
print(" C sequence:",cseq)
print("RC sequence:",rcseq)

import Bio.SeqIO#---------------------------------------------------------
from Bio import SeqIO
from Bio.SeqIO import parse

from MyNucStuff import *#-------------------------------------------------
from codon_table import *
import sys

if len(sys.argv) < 3:
    print("Require codon table and DNA sequence on command-line.")
    sys.exit(1)

table = read_codons_from_filename(sys.argv[1])
seq = read_seq_from_filename(sys.argv[2])

if is_init(table,seq[:3]):
    print("Initial codon is a translation start codon")

for frame in (1,2,3):
  print("Frame",frame,"(forward):",translate(table,seq,frame))

def read_codons_from_filename(codonfile):#IN CODON_TABLE.PY--------------
    f = open(codonfile)
    data = {}
    for l in f:
        sl = l.split()
        key = sl[0]
        value = sl[2]
        data[key] = value
    f.close()

    b1 = data['Base1']
    b2 = data['Base2']
    b3 = data['Base3']
    aa = data['AAs']
    st = data['Starts']

    codon_table = {}
    n = len(aa)
    for i in range(n):
        codon = b1[i] + b2[i] + b3[i]
        isInit = (st[i] == 'M')
        codon_table[codon] = (aa[i], isInit)
    return codon_table

def amino_acid(table,codon):
    # magic
    return aa

def is_init(table,codon):
    # magic
    return init

def get_ambig_aa(table,codon):
    # magic
    return aa

def translate(table,seq,frame):
    # magic
    return aaseq