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
sequence_length = len(dna_sequence)

#Compute Variable values
first_translation_frame_start = dna_sequence[0:]
second_translation_frame_start = dna_sequence[1:]
third_translation_frame_start = dna_sequence[2:]
PositionOfATG = dna_sequence.find(methionine_sequence.lower()) + 1
Methionine_Frame = (PositionOfATG) % 3

#Output results
print("Methionine Position", PositionOfATG)
print("Methionine Located in Frame" , Methionine_Frame)

#------------------------------------------------------

# Program input
cars = 100
people_per_car = 4
drivers = 30
passengers = 90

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
