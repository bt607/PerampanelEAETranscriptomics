#codon_table module
import sys

#Read Codons from File---------------------------------
def read_codons_from_filename(codonfile):
#----------------EXCEPTION
    try:
        f = open(codonfile)
    except IOError:
        print("Cannot open codon table file", codonfile)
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

    codon_table = {}
    n = len(aa)
    for i in range(n):
        codon = b1[i] + b2[i] + b3[i]
        isInit = (st[i] == 'M')
        codon_table[codon] = (aa[i], isInit)
    return codon_table

#Determine Amino Acid from Codon------------------------
def amino_acid(codon_table,codon):
    if codon in codon_table:
        aa = codon_table[codon][0]
    elif "N" in codon:
        aa = get_ambig_aa(codon_table,codon)
    else:
         aa = "X"
    return aa

#Determine Start Codon Status--------------------------
def is_init(codon_table,codon):
#----------------EXCEPTION
    try:
        if codon_table[codon][1] == True:
            init = True
        else:
            init = False
    except KeyError:
        print("Cannot determine Start codon status")
        init = False
    return init

#Determine Amino Acid from Ambiguous Codon-------------
def get_ambig_aa(codon_table,codon):
    amino_acids = set()

    for nuc in "ATGC":
        new_codon = codon.replace("N", nuc)
        amino_acids.add(amino_acid(codon_table, new_codon))
    if len(amino_acids) == 1:
        return amino_acids.pop()
    else:
        aa = "X"
    return aa

#Determine Amino Acid Sequence--------------------------
def translate(codon_table,seq,frame):
    aaseq = ""
    start = False

    for i in range(frame-1, len(seq), 3):
        codon = seq[i:i + 3]

        if len(codon) < 3: #Check Length of Codon
            break

        aa = amino_acid(codon_table,codon) #Amino Acid Equivalency

        if start == False: #Check For Start Position
            if codon in codon_table and is_init(codon_table,codon):
                start = True
            else:
                continue

        if aa == "*": #Check For Stop Codon/Amino Acid
            start = False
            continue

        aaseq += aa
    return aaseq