#Exercise 3.1
#Filename hard-coded --> need to add as parameter in configuration via sys.argv[]
filename = "C:\\Users\\briea\\PycharmProjects\\BINF5240_Class\\sequence_2.txt"

#Section to read the file------------------------------------
with open(filename, "r") as f:
    input_seq = f.read()

#Section to separate the file into lines----------------------
primers = input_seq.splitlines()

#Function to find the reverse complement sequence--------------
def reverse_comp(sequence):
    reverse_sequence = sequence[::-1]
    reverse_complement = ""

    for nuc in reverse_sequence:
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

        reverse_complement = reverse_complement + comp

    return reverse_complement

#Section to process lines and print reverse comp primers---------
for data in primers:
    data = data.strip()
    data = data.split()

    firstprimer_rvrscomp = reverse_comp(data[0])
    secondprimer_rvrscomp = reverse_comp(data[1])
    comments = " ".join(data[2:])

    print(firstprimer_rvrscomp, secondprimer_rvrscomp, comments)