#MyNucStuff module
import sys

class DNAseq:
    def __init__(self, seq="", name=""):
        self.seq = seq
        self.name = name
    def read(self, filename):
        try:
            self.seq=''.join(open(filename).read().split()).upper()
        except IOError:
            print("Cannot open sequence file:", filename)
            sys.exit(1)
    def reverse(self):
        return self.seq[::-1]
    def complement(self):
        d = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C', 'N': 'N'}
        try:
            comp = ''.join(map(d.get, self.seq))
        except TypeError:
            print("Cannot comprehend nucleotide sequence")
            comp = '...'
        return comp
    def reverseComplement(self):
        return ''.join(reversed(self.complement()))
    def length(self):
        return len(self.seq)
    def find_codon(self, codon):
        return self.seq.find(codon) + 1
    def find_frame(self, codon):
        position = self.seq.find(codon)
        frame = (position % 3) + 1
        return frame
    def at_content(self):
        a_count = self.seq.count('A')
        t_count = self.seq.count('T')
        at_count = a_count + t_count
        try:
            at_percent = (at_count / len(self.seq)) * 100
        except ZeroDivisionError:
            print("Cannot calculate at content")
            return "Unknown"
        return at_percent
    def gc_content(self):
        g_count = 0
        c_count = 0
        for nuc in self.seq:
            if nuc == "G":
                g_count = g_count + 1
            if nuc == "C":
                c_count = c_count + 1
        gc_count = g_count + c_count
        try:
            gc_percent = (gc_count / len(self.seq)) * 100
        except Exception as e:
            print("Cannot calculate GC content:", e)
            return "Unknown"
        return gc_percent
    def palindrome_status(self):
        palindrome = True

        for i in range(0, len(self.seq) // 2):
            corresponding_nuc = len(self.seq) - i - 1

            if self.seq[i] != self.complement()[corresponding_nuc]:
                palindrome = False
                break
        return palindrome
    def __str__(self):
        asstr = ">" + self.name + "\n" + self.seq
        return asstr