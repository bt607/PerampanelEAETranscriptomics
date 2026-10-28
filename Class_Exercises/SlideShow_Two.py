#SlideShow Two

# Program input-----------------------------------------------------
cars = 100.0
people_per_car = 4.0
drivers = 30.0
passengers = 90.0

# Compute the dependent values
cars_not_driven = cars - drivers
cars_driven = drivers
carpool_capacity = cars_driven * people_per_car
average_people_per_car = ( drivers + passengers ) / cars_driven
people_in_last_car = ( drivers + passengers - 1 ) % people_per_car + 1

# Output the results
print("There are", cars, "cars available.")
print("There are only", drivers, "drivers available.")
print("There will be", cars_not_driven, "empty cars today.")
print("We can transport", carpool_capacity, "people today.")
print("We have", passengers, "to carpool today.")
print("We need to put about", average_people_per_car, "in each car.")
print("There are", people_in_last_car, "people in the last car.")

# DNA is cool!--------------------------------------------------------
dna_sequence = 'gcatgacgttattacgactctgtgtggcgtctgctggg'

# Compute dependent values
first_nucleotide = dna_sequence[0]
last_nucleotide = dna_sequence[-1]
first_four_nucs = dna_sequence[0:4]
last_ten_nucs = dna_sequence[-10:]
sequence_length = len(dna_sequence)

# Output results
print("First nucleotide",first_nucleotide)
print("Last nucleotide",last_nucleotide)
print("First four nucleotides",first_four_nucs)
print("Last ten nucleotides",last_ten_nucs)
print("Sequence length",sequence_length)

# DNA is cool!--------------------------------------------------------
dna_sequence = 'gcatgacgttattacgactctgtgtggcgtctgctggg'
oligo1 = 'ATTCG'
oligo2 = 'TCGAT'

# Compute dependent values, using arithmetic and string methods
ligated_oligos = oligo1 + oligo2
tandem_repeat = oligo1*6
polya = 'A'*20
in_uppercase_symbols = dna_sequence.upper()
NumberOfA = dna_sequence.count('a')
PositionOfT = dna_sequence.find('t')
rna_sequence = dna_sequence.replace('t','u')

# Output results
print("Ligated oligos",ligated_oligos)
print("Tandem repeat",tandem_repeat)
print("Polynucleotide run",polya)
print("Uppercase",in_uppercase_symbols)
print("Number of Adenine",NumberOfA)
print("Position of first Thymine",PositionOfT)
print("As RNA",rna_sequence)