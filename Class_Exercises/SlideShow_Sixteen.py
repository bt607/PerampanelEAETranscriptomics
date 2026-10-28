#SlideShow Sixteen

s = 'ACGTACGTACGTACGT'#----------------------------------
print(s.count('T'))
print(s.replace('T','U'))

l = [6,5,4,3,2,1]
l.append(10)
l.sort()

s = set()
s.add(1)
s.add(2)

import Bio.SeqIO#-----------------------------------------
thefile = open("ls_orchid.fasta")
for seq_record in Bio.SeqIO.parse(thefile, "fasta"):
    print(seq_record.id)
    print(seq_record.description)
    print(seq_record.seq)
thefile.close()

class DNASeq:#-------------------------------------------
    def reverse(self):
        return self.seq[::-1]
    def complement(self):
        d = {'A':'T','C':'G','G':'C','T':'A'}
        return ''.join(map(d.get,self.seq))
    def reverseComplement(self):
        return ''.join(reversed(self.complement()))
    def length(self):
        return len(self.seq)

ds = DNASeq()
ds.seq = 'ACGTACGTACGT'
ds.name = 'My sequence'
print(ds.complement(), ds.length(), ds.reverseComplement())

class DNASeq:#------------------------------------------
    #....
    def length(self):
        return len(self.seq)
    def freq(self,nuc):
        return self.seq.count(nuc)
    def percentGC(self):
        gccount = self.freq('C') + self.freq('G')
        return 100*float(gccount)/self.length()

ds = DNASeq()
ds.seq = 'ACGTACGTACGT'
ds.name = 'My sequence'
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())

class DNASeq:#-------------------------------------------
    #....
    def length(self):
        return len(self.seq)
    def freq(self,nuc):
        return self.seq.count(nuc)
    def percentGC(self):
        gccount = self.freq('C') + self.freq('G')
        return 100*float(gccount)/self.length()
    def __str__(self):
        asstr = ">"+self.name+"\n"+self.seq
        return asstr

ds = DNASeq()
ds.seq = 'ACGTACGTACGT'
ds.name = 'My sequence'
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())
print(ds)

class DNASeq:#------------------------------------------
    def __init__(self,seq,name):
        self.seq = seq
        self.name = name
    #....

ds = DNASeq('ACGTACGTACGTACGT', 'My sequence')
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())

class DNASeq:#--------------------------------------------
    def __init__(self):
        self.seq = ""
        self.name = ""
    def read(self,filename):
        self.seq = ''.join(open(filename).read().split())
    #....

ds = DNASeq()
ds.name = 'Anthrax SASP'
ds.read('anthrax_sasp.nuc')
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())

class DNASeq:#---------------------------------------------
    def __init__(self,seq="",name=""):
        self.seq = seq
        self.name = name
    def read(self,filename):
        self.seq = ''.join(open(filename).read().split())
    #....

ds = DNASeq(name='Anthrax SASP')
ds.read('anthrax_sasp.nuc')
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())

class DNASeq:#----------------------------------------------
    def __init__(self,seq="",name=""):
        self.seq = seq
        self.name = name
    def read(self,filename):
        self.seq = ''.join(open(filename).read().split())
    def reverse(self):
        return self.seq[::-1]
    def complement(self):
        d = {'A':'T','C':'G','G':'C','T':'A'}
        return ''.join(map(d.get,self.seq))
    def reverseComplement(self):
        return ''.join(reversed(self.complement()))
    def length(self):
        return len(self.seq)
    def freq(self,nuc):
        return self.seq.count(nuc)
    def percentGC(self):
        gccount = self.freq('C') + self.freq('G')
        return 100*float(gccount)/self.length()
    def __str__(self):
        asstr = ">"+self.name+"\n"+self.seq
        return asstr

from DNASeq import DNASeq#-----------------------------------

ds = DNASeq('ACGTACGTACGTACGT','My sequence')
print(ds.complement(),ds.length(),ds.reverseComplement())
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())
print(ds)

ds = DNASeq()
ds.read('anthrax_sasp.nuc')
print(ds.complement(),ds.length(),ds.reverseComplement())
print(ds.freq('C'),ds.freq('G'),ds.length(),ds.percentGC())
print(ds)

from DNASeq import *#----------------------------------------
from codon_table import *
import sys

if len(sys.argv) < 3:
    print("Require codon table and DNA sequence on command-line.")
    sys.exit(1)

codons = codon_table()
codons.read(sys.argv[1])

seq = DNASeq()
seq.read(sys.argv[2])

if codons.startswith_init(seq):
    print("Initial codon is an initiation codon")

for frame in (1,2,3):
    print("Frame",frame,"(forward):",codons.translate(seq,frame))

class codon_table:#IN CODON_TABLE.PY--------------------------
    def __init__(self):
        self.table = {}
    def read(self,filename):
        # magic
    def amino_acid(self,codon):
        # magic
        return aa
    def is_init(self,codon):
        # magic
        return result
    def get_ambig_aa(self,codon):
        # magic
        return aa
    def startswith_init(self,seq):
        # magic
        return result
    def translate(self,seq,frame):
        # magic
        return aaseq

from MyNucStuff import *#--------------------------------------
from codon_table import *
import sys

if len(sys.argv) < 3:
    print("Require codon table and", \
          "DNA sequence on command-line.")
    sys.exit(1)

codons = read_codons(sys.argv[1])
seq = read_seq(sys.argv[2])

if is_init(codons,seq[:3]):
    print("Initial codon")
print(translate(codons,seq,1))

#VS

from DNASeq import *
from codon_table import *
import sys

if len(sys.argv) < 3:
    print("Require codon table and", \
          "DNA sequence on command-line.")
    sys.exit(1)

codons = codon_table()
codons.read(sys.argv[1])

seq = DNASeq()
seq.read(sys.argv[2])

if codons.startswith_init(seq):
    print("Initial codon")

print(codons.translate(seq,1))