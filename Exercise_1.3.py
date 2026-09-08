#Exercise 1.3

#Definition of Variables
dna_sequence = 'gcatcacgttatgtcgactctgtgtggcgtctgctggg'
methionine_sequence = 'ATG'

cars = 100
people_per_car = 4
drivers = 30
passengers = 90

#-------------------------------------------------------
#Function One------- Finding the length of a sequence

#Function Two------- Finding the position of a codon; using codon "gtg"

#Function Three------- Finding the frame of a codon; using codon "ATG"
    frame = (position % 3)
    return frame

#Function Four------- Reversing a codon; using codon "ATG"
def reverse_sequence(codon):
    return codon [::-1]

#Function Five------- Converting a codon to lowercase; using codon "ATG"
def lowercase(codon):
    return codon.lower()

#Function Six------- Determining the nucleotide content; using nucleotide "A" and "T"
    at_count = a_count + t_count
    return at_percent

#Function Seven------- Determining the average number of people per car
def average_people_per_car(drivers, passengers):
    cars_driven = drivers
    average = (drivers + passengers) / cars_driven
    return average

#Function Eight------- Determining the number of people in the last car
def people_in_last_car(drivers, passengers, people_per_car):
    total_people = drivers + passengers
    remaining_people = (total_people - 1) % people_per_car + 1
    return remaining_people

#Function Nine------- Determining the carpool capacity
def carpool_capacity(drivers, people_per_car):
    cars_driven = drivers
    return capacity

#Function Ten------- Determining the percent of cars not used
def percent_cars_not_used(cars, drivers):
    cars_not_used = cars - drivers
    percent_not_used = (cars_not_used / cars) * 100
    return percent_not_used

#---------------------------------------------------------
#Output Results
print("The length of the DNA sequence is", length(dna_sequence))

x= "gtg"
print("The codon", x, "is found at nucleotide position", find_codon(dna_sequence, x))
print("The codon", methionine_sequence, "is found in frame", find_frame (dna_sequence, methionine_sequence.lower()))
print("The reverse sequence of", methionine_sequence, "is", reverse_sequence(methionine_sequence))
print("The lowercase sequence of", methionine_sequence, "is", lowercase(methionine_sequence))
print("The AT content in the DNA sequence is", at_content(dna_sequence))
print("The average number of people in a car is:", average_people_per_car (drivers, passengers))
print("The number of people in the last car is:", people_in_last_car (drivers, passengers, people_per_car))
print("The carpool capacity is:", carpool_capacity (drivers, people_per_car))
print("The percent of cars not used is:", percent_cars_not_used (cars, drivers))