#Exercise 1.1 Part 1

#Variable Identity
methionine_sequence = 'ATG'

#Compute Variable values
reverse_sequence = methionine_sequence.lower() [::-1]

#Output results
print("Methionine Sequence", reverse_sequence)

#----------------------------------------------------
#Exercise 1.1 Part 2

#Variable Identity
methionine_sequence = 'ATG'
dna_sequence = 'gcatcacgttatgtcgactctgtgtggcgtctgctggg'

#Compute Variable values
first_translation_frame_start = dna_sequence[0:]
second_translation_frame_start = dna_sequence[1:]
third_translation_frame_start = dna_sequence[2:]
PositionOfATG = dna_sequence.find(methionine_sequence.lower())
Methionine_Frame = PositionOfATG % 3 + 1

#Output results
print("Methionine Position", str(PositionOfATG + 1))
print("Methionine Located in Frame", Methionine_Frame)