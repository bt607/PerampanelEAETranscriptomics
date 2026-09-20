#Exercise 3.3
import sys
nucleotide_sequence = sys.argv[1]
codon_table = sys.argv[2]

with open(nucleotide_sequence) as f:
    sequence_data = f.read()

sequence_data = "".join(sequence_data.splitlines())

with open(codon_table) as f:
    codon_data = f.read()

#Reading/Defining the lines in codon table-------------------------------------------
lines = codon_data.strip().splitlines()

AAs = lines[0].split()[2]
Starts = lines[1].split()[2]
Base1 = lines[2].split()[2]
Base2 = lines[3].split()[2]
Base3 = lines[4].split()[2]

#Creating codon dictionary--------------------------------------------------
codon_dictionary = {}

for i in range(len(AAs)):
    codon = Base1[i] + Base2[i] + Base3[i]
    codon_dictionary[codon] = AAs[i]

#Determining the amino acid sequence-----------------------------------------
def AA_sequence(sequence):
    amino_acid_sequence = ""
    initial_codon = sequence[0:3]

    for i in range(len(Starts)):
        codon = Base1[i] + Base2[i] + Base3[i]
        if codon == initial_codon:
            if Starts[i] == "M":
                print("The initial codon is", initial_codon, "and it is a start codon")
            else:
                print("The initial codon is", initial_codon, "and it is not a start codon")

    for i in range(0, len(sequence), 3):
        codon = sequence[i:i + 3]
        if len(codon) < 3:
            break

        if codon in codon_dictionary:
            amino_acid = codon_dictionary[codon]
        else:
            amino_acid = "X"

        if amino_acid == "*":
            break

        amino_acid_sequence += amino_acid

    return amino_acid_sequence
#Output results-------------------------------------------------------------
print("The amino acid sequence is:", AA_sequence(sequence_data))

print(codon_data)