#Exercise 1.4

#Definition of Variables
Anthrax_sequence = "TTGAGTAGACGAAGAGGTGTCATGTCAAATCAATTTAAAGAAGAGCTTGCAAAAGAGCTAGGCTTTTATGATGTTGTTCAGAAAGAAGGATGGGGCGGAATTCGTGCGAAAGATGCTGGTAACATGGTGAAACGTGCTATAGAAATTGCAGAACAGCAATTAATGAAACAAAACCAGTAG"
methionine_sequence = "ATG"
leucine_sequence = "TTG"
Unknown_seq = "GCAGTAGTAGCGATCGATCGATGATCAGTCGATCATGCTAGCTAGCTAGCTTCAGTGGATCGGTAAGCCTAGCTAGCTGGATCGGATGGCTGAGTGCGATGC"
Unknown_seq_2 = "GCGATCGAGCTAGCTAGCTAGCTAGCTGGGTAGGGCTGGATCGGATCGGATGACTGGGATTCCCGAATTGGACTGATTTGCCATGC"
Unknown_seq_3 = "AGCTACGTAGCTAGCTTGGTCCCTAGCTAGCTATGGTCAAAGCCCTAGCTCAGCTCCCGATCCGATCGCTAGCTGTAGTCGATGGTGGTAGCTAGGCTAGCTGATCGATCGA"

#-------------------------------------------------
def find_start_codon(sequence, codon):
    start_codon = sequence.find(codon)

    if start_codon == codon:
        inicodon = True
    else:
        inicodon = False
    return inicodon

def find_frame(sequence,codon):

    if frame == 1:
        start = True
    else:
        start = False
    return start

def length(sequence):
    return len(sequence)

def amino_acid_count(sequence,codon, codon_2):
    start_position = min(sequence.find(codon), sequence.find(codon_2))
    count = 0

    for i in range(start_position, len(sequence),3):
        codon = sequence[i:i+3]

        if codon == "TAA" or codon == "TAG" or codon == "TGA":
            break
        else:
            count = count + 1
    return count

def gc_content(sequence):
    g_count = 0
    c_count = 0

    for nuc in sequence:
        if nuc == "G":
            g_count = g_count + 1
        if nuc == "C":
            c_count = c_count + 1
    gc_count = g_count + c_count
    gc_percent = (gc_count / len(sequence)) * 100
    return gc_percent

#-----------------------------------------------------------
#Output Results
print("The [SASP] gene starts with Methionine:", inicodon)

print("The [SASP] gene has a frame 1 Met codon:", start)

codon = methionine_sequence
codon_2= leucine_sequence