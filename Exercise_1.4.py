#Exercise 1.4

#Definition of Variables
Anthrax_sequence = "TTGAGTAGACGAAGAGGTGTCATGTCAAATCAATTTAAAGAAGAGCTTGCAAAAGAGCTAGGCTTTTATGATGTTGTTCAGAAAGAAGGATGGGGCGGAATTCGTGCGAAAGATGCTGGTAACATGGTGAAACGTGCTATAGAAATTGCAGAACAGCAATTAATGAAACAAAACCAGTAG"
methionine_sequence = "ATG"
leucine_sequence = "TTG"
Unknown_seq = "GCAGTAGTAGCGATCGATCGATGATCAGTCGATCATGCTAGCTAGCTAGCTTCAGTGGATCGGTAAGCCTAGCTAGCTGGATCGGATGGCTGAGTGCGATGC"
Unknown_seq_2 = "GCGATCGAGCTAGCTAGCTAGCTAGCTGGGTAGGGCTGGATCGGATCGGATGACTGGGATTCCCGAATTGGACTGATTTGCCATGC"
Unknown_seq_3 = "AGCTACGTAGCTAGCTTGGTCCCTAGCTAGCTATGGTCAAAGCCCTAGCTCAGCTCCCGATCCGATCGCTAGCTGTAGTCGATGGTGGTAGCTAGGCTAGCTGATCGATCGA"

#-------------------------------------------------
# Determining if the SASP gene starts with a Met codon
def find_start_codon(sequence, codon):
    start_codon = sequence.find(codon)

    if start_codon == codon:
        inicodon = True
    else:
        inicodon = False
    return inicodon

# Determining if the SASP gene has a frame 1 start codon
def find_frame(sequence,codon):
    position = sequence.find(codon) + 1
    frame = position % 3

    if frame == 1:
        start = True
    else:
        start = False
    return start

#Determining the number of nucleotides in the SASP gene
def length(sequence):
    return len(sequence)

#Determining the number of amino-acids in the SASP gene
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

#Determining the GC content (% G or C nucleotides) in the gene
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
inicodon = find_start_codon(Unknown_seq_3, methionine_sequence)
print("The [SASP] gene starts with Methionine:", inicodon)

start = find_frame(Unknown_seq_3,methionine_sequence)
print("The [SASP] gene has a frame 1 Met codon:", start)
print("There are", length(Unknown_seq_3), "nucleotides in the gene.")

codon = methionine_sequence
codon_2= leucine_sequence
print("The [SASP] gene has", amino_acid_count(Unknown_seq_3, codon, codon_2), "amino acids")
print("The GC content of the [SASP] gene is", gc_content(Unknown_seq_3))