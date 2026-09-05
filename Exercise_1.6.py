#Exercise 1.6 Part 1

# Compute the sum of the first n integers...
n = 10
total = 0 #First Error - Needed to initialize total with total = 0

for i in range(1, n + 1): #Second Error - Needed to update range (1,n) to include 10 with (1, n + 1)
  total = total + i

print(total) #Third Error - Needed to remove print() function from the for statement with separate line

#----------------------------------------------
#Exercise 1.6 Part 2

#Definition of Variables
n = 10

#Function to compute the sum of the first n integers
def total_sum(n):
  total = 0

  for i in range(1, n + 1):
    total = total + i
  return total

#Output Results
print("The sum of the first n integers is:", total_sum(n))
#------------------------------------------------
#Exercise 1.6 Part 3

#Definition of Variables
n = 10

#Function to compute the sum of the first n integers -- ChatGPT Assistance
def total_sum(n):
  return n * (n + 1) // 2

#Output Results
print("The sum of the first n integers (with ChatGPT assistance) is:", total_sum(n))