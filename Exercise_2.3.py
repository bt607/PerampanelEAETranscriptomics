#Exercise 2.3

import sys

#Configurations for Part One --------------------
cars = int(sys.argv[1])
people_per_car = int(sys.argv[2])
drivers = int(sys.argv[3])
passengers = int(sys.argv[4])

#Configurations for Part Two --------------------
sequence = sys.argv[5]
codon = sys.argv[6]

#Configurations for Part Three -----------------------
sequence_2 = sys.argv[7]

manipulation = input("Type Command: ")

# Functions for Part One --------------------------------------------
def average_people_per_car(drivers, passengers): #Determining the average number of people per car
    cars_driven = drivers
    average = (drivers + passengers) / cars_driven
    return average
def people_in_last_car(drivers, passengers, people_per_car): #Determining the number of people in the last car
    total_people = drivers + passengers
    remaining_people = (total_people - 1) % people_per_car + 1
    return remaining_people
def carpool_capacity(drivers, people_per_car): #Determining the carpool capacity
    cars_driven = drivers
    capacity = cars_driven * people_per_car
    return capacity
def percent_cars_not_used(cars, drivers): #Determining the percent of cars not used
    cars_not_used = cars - drivers
    percent_not_used = (cars_not_used / cars) * 100
    return percent_not_used

#Functions for Part Two----------------------------------------
def length(sequence): #Determining length of the sequence
    return len(sequence)
def find_frame(sequence, codon): #Finding the frame of a codon
    position = sequence.find(codon)
    frame = (position % 3) + 1
    return frame
def gc_content(sequence): #Determining the percent GC content
    g_count = sequence.count('g')
    c_count = sequence.count('c')
    gc_count = g_count + c_count
    gc_percent = (gc_count / len(sequence)) * 100
    return gc_percent

#Functions for Part Three --------------------------------------
def complement(nuc): #Determine nucleotide complements
    nucleotides = 'ATGCatgc'
    complements = 'TACGtacg'
    i = nucleotides.find(nuc)
    if i >=0:
        comp = complements[i]
    else:
        comp = nuc
    return comp
def palindrome_status(sequence_2): #Determine if primer is a palindrome
    palindrome = True
    for i in range(0, len(sequence_2) // 2):
        corresponding_nuc = len(sequence_2) - i - 1
        if sequence_2[i] != complement(sequence_2[corresponding_nuc]):
            palindrome = False
            break
    return palindrome

#Output results for Part One ------------------------------
if manipulation == "Average":
    print("The average people per car is:", average_people_per_car(drivers, passengers) )
elif manipulation == "Last Car":
    print("The number of people in the last car is:", people_in_last_car(drivers, passengers, people_per_car))
elif manipulation == "Carpool Capacity":
    print("The carpool capacity is:", carpool_capacity(drivers, people_per_car))
elif manipulation == "Cars Not Used":
    print("The percent of cars not used is:", percent_cars_not_used(cars, drivers))

#Output results for Part Two ----------------------------------
elif manipulation == "Sequence Length":
    print("The length of the sequence is:", length(sequence))
elif manipulation == "Frame":
    print("The frame is:", find_frame(sequence, codon))
elif manipulation == "GC Content":
    print("The gc content is:", gc_content(sequence))

#Output results for Part Three --------------------------------
elif manipulation == "Palindrome Status":
    print("The palindrome status is:", palindrome_status(sequence_2))
else:
    print("Error")