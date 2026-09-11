#Exercise 2.2

filename = "C:\\Users\\briea\\PycharmProjects\\BINF5240_Class\\sequence_1.txt"

with open(filename, "r") as f:
    lines = f.readlines()
    input_seq = "".join(lines)

manipulation = input("Type your command (Complement, Reverse, or ReverseComplement): ")

#-----------------------------------------------------------
#Function to find the complement sequence
def complement(sequence):
    complement = ""

    for nuc in sequence:
        if nuc == 'A':
            comp = 'T'
        elif nuc == 'T':
            comp = 'A'
        elif nuc == 'C':
            comp = 'G'
        elif nuc == 'G':
            comp = 'C'
        elif nuc == 'a':
            comp = 't'
        elif nuc == 't':
            comp = 'a'
        elif nuc == 'c':
            comp = 'g'
        elif nuc == 'g':
            comp = 'c'
        else:
            comp = nuc

        complement = complement + comp

    return complement

#Function to find the reverse sequence
def reverse(sequence):
    reverse_seq = sequence[::-1]
    return reverse_seq

#----------------------------------------------------------------
#Output results
if manipulation == "Reverse":
    print("Original sequence:", input_seq)
    print("Reverse sequence:", reverse(input_seq))
elif manipulation == "Complement":
    print("Original sequence:", input_seq)
    print("Complement sequence:", complement(input_seq))
elif manipulation == "ReverseComplement":
    print("Original sequence:", input_seq)
    print("Reverse Complement sequence:", complement(reverse(input_seq)))
else:
    print("Error")