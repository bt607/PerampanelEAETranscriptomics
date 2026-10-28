#codon_table module
import sys

class codon_table:
    def __init__(self):
        self.table = {}
    def read(self, filename):
        try:
            f = open(filename)
        except IOError:
            print("Cannot open codon table file", filename)
            sys.exit(1)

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

        self.table = {}
        n = len(aa)
        for i in range(n):
            codon = b1[i] + b2[i] + b3[i]
            isInit = (st[i] == 'M')
            self.table[codon] = (aa[i], isInit)
    def amino_acid(self,codon):
        if codon in self.table:
            aa = self.table[codon][0]
        elif "N" in codon:
            aa = self.get_ambig_aa(codon)
        else:
            aa = "X"
        return aa
    def is_init(self,codon):
        try:
            if self.table[codon][1] == True:
                init = True
            else:
                init = False
        except KeyError:
            print("Cannot determine Start codon status")
            init = False
        return init
    def get_ambig_aa(self,codon):
        amino_acids = set()

        for nuc in "ATGC":
            new_codon = codon.replace("N", nuc)
            amino_acids.add(self.amino_acid(new_codon))
        if len(amino_acids) == 1:
            return amino_acids.pop()
        else:
            aa = "X"
        return aa
    def startswith_init(self,seq):
        init_codon = seq.seq[:3]
        return self.is_init(init_codon)
    def translate(self,seq,frame):
        aaseq = ""
        start = False

        for i in range(frame-1, len(seq.seq), 3):
            codon = seq.seq[i:i + 3]

            if len(codon) < 3: #Check Length of Codon
                break

            aa = self.amino_acid(codon) #Amino Acid Equivalency

            if start == False: #Check For Start Position
                if codon in self.table and self.is_init(codon):
                    start = True
                else:
                    continue

            if aa == "*": #Check For Stop Codon/Amino Acid
                start = False
                continue

            aaseq += aa
        return aaseq