#Exercise 1.4

#Definition of Variables
Anthrax_sequence = "TTGAGTAGACGAAGAGGTGTCATGTCAAATCAATTTAAAGAAGAGCTTGCAAAAGAGCTAGGCTTTTATGATGTTGTTCAGAAAGAAGGATGGGGCGGAATTCGTGCGAAAGATGCTGGTAACATGGTGAAACGTGCTATAGAAATTGCAGAACAGCAATTAATGAAACAAAACCAGTAG"
methionine_sequence = "ATG"
leucine_sequence = "TTG"
Unknown_seq = "GCAGTAGTAGCGATCGATCGATGATCAGTCGATCATGCTAGCTAGCTAGCTTCAGTGGATCGGTAAGCCTAGCTAGCTGGATCGGATGGCTGAGTGCGATGC"
Unknown_seq_2 = "GCGATCGAGCTAGCTAGCTAGCTAGCTGGGTAGGGCTGGATCGGATCGGATGACTGGGATTCCCGAATTGGACTGATTTGCCATGC"
Unknown_seq_3 = "AGCTACGTAGCTAGCTTGGTCCCTAGCTAGCTATGGTCAAAGCCCTAGCTCAGCTCCCGATCCGATCGCTAGCTGTAGTCGATGGTGGTAGCTAGGCTAGCTGATCGATCGA"

#-------------------------------------------------
# Function One - Determining if the sequence starts with a Met codon
def find_start_codon(sequence, codon):
    start_codon = sequence.find(codon)

    if start_codon == codon:
        inicodon = True
    else:
        inicodon = False
    return inicodon

# Function Two - Determining if the sequence has a frame 1 Met codon
def find_frame(sequence,codon):
    position = sequence.find(codon) + 1
    frame = position % 3

    if frame == 1:
        start = True
    else:
        start = False
    return start

# Function Three - Determining the number of nucleotides in the sequence
def length(sequence):
    return len(sequence)

# Function Four - Determining the number of amino-acids in the sequence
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

# Function Five - Determining the GC content (% G or C nucleotides) in the sequence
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
inicodon = find_start_codon(Anthrax_sequence, methionine_sequence)
print("The [SASP] gene starts with Methionine:", inicodon)

start = find_frame(Anthrax_sequence,methionine_sequence)
print("The [SASP] gene has a frame 1 Met codon:", start)
print("There are", length(Anthrax_sequence), "nucleotides in the gene.")

codon = methionine_sequence
codon_2= leucine_sequence
print("The [SASP] gene has", amino_acid_count(Anthrax_sequence, codon, codon_2), "amino acids")
print("The GC content of the [SASP] gene is", gc_content(Anthrax_sequence))