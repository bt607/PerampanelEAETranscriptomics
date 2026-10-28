#SlideShow Fifteen

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}#-----------------
print(compl_dict)
print(compl_dict['X'])

alist = [1,2,3,4,5]#-----------------------------------------------
print(alist)
print(alist[10])

shouldBeAnInt = 'jkfldsjlfalsjfdalja'#-----------------------------
print(int(shouldBeAnInt))

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}#-----------------
print(compl_dict)

if 'X' in compl_dict:
    print(compl_dict['X'])

alist = [1,2,3,4,5]
print(alist)

if len(alist) > 10:
    print(alist[10])

intstr = '1 4 bad integer'#---------------------------------------

good = True
for c in intstr:
    if c not in '0123456789':
        good = False
        break

if not good:
    print("Not an integer")
else:
    print(int(intstr))

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}#-----------------
alist = [1,2,3,4,5]
intstr = 'fdjklsafjlajflajlfa'

try:
    print(compl_dict['X'])
except KeyError:
    print("No such nucleotide")

try:
    print(alist[10])
except IndexError:
    print("List is too short")

try:
    print(int(intstr))
except ValueError:
    print("Not an integer")

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}#----------------
alist = [1,2,3,4,5]
intstr = 'fdjklsafjlajflajlfa'

try:
    print(compl_dict['X'])
except KeyError:
    pass

try:
    print(alist[10])
except IndexError:
    pass

try:
    print(int(intstr))
except ValueError:
    pass

compl_dict = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}#---------------

try:
    print(compl_dict['X'])
except:
    print("Exception occurred")

try:
    print(compl_dict['X'])
except KeyError:
    print("KeyError exception occurred")

line = '1,3.2,abcdef,-1,1.3e+20,  -.4  ,  +10   ,e+20'#----------

for valstr in line.split(','):
    try:
        value = valstr
        value = float(valstr)
        value = int(valstr)
    except ValueError:
        pass
    print(repr(valstr), type(value), value)

# Import the required modules-------------------------------------
import sys
import os.path

# Check there is user input
if len(sys.argv) < 2:
    print("Please provide a DNA sequence file", end=" ")
    print("on the command-line.")
    sys.exit(1)

# Assign the user input to variables
seqfile = sys.argv[1]

if not os.path.exists(seqfile):
    print("Can't find sequence file:",seqfile)
    sys.exit(1)

# define functions
def readseq(filename):
    return ''.join(open(seqfile).read().split())

seq = readseq(seqfile)

# rest of program
print(seq)

# Import the required modules-----------------------------------
import sys

# define functions
def readseq(filename):
    return ''.join(open(seqfile).read().split())

try:
    seqfile = sys.argv[1]
    seq = readseq(seqfile)

except IndexError:
    print("Please provide a DNA sequence file", end=" ")
    print("on the command-line.")
    sys.exit(1)

except IOError:
    print("Can't find sequence file:",seqfile)
    sys.exit(1)

# rest of program
print(seq)