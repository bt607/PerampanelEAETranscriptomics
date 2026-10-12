#MyNucStuff module
import sys

#Function to Read Sequence from File----------------------------------------------
def read_seq_from_filename(seq_filename):
#----------------EXCEPTION
    try:
        seq_file = open(seq_filename)
        dna_seq = ''.join(seq_file.read().split())
        dna_seq = dna_seq.upper()
        seq_file.close()
    except IOError:
        print("Cannot open sequence file:", seq_filename)
        sys.exit(1)
    return dna_seq

#Function to Determine Complement Sequence-----------------------------------------
compl_dict = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C', 'N': 'N'}
def complement(seq):
#----------------EXCEPTION
    try:
        comp = ''.join(map(compl_dict.get, seq))
    except TypeError:
        print("Cannot comprehend nucleotide sequence")
        comp = '...'
    return comp

#Function to Determine Reverse Sequence---------------------------------------------
def revseq(seq):
    return ''.join(reversed(seq))

#Function to Determine Reverse Complement Sequence---------------------------------
def reverseComplement(seq):
    return complement(revseq(seq))

#(Extra) Function to Find a Codon----------------------------------------------------------
def find_codon(sequence, codon):
    return sequence.find(codon) + 1

#(Extra) Function to Find a Frame----------------------------------------------------------
def find_frame(sequence, codon):
    position = sequence.find(codon)
    frame = (position % 3) + 1
    return frame

#(Extra) Function to Convert Codon to Lowercase--------------------------------------------
def lowercase(codon):
    return codon.lower()

#(Extra) Function to Determine AT Content--------------------------------------------------
def at_content(sequence):
    a_count = sequence.count('a')
    t_count = sequence.count('t')
    at_count = a_count + t_count
#----------------EXCEPTION
    try:
        at_percent = (at_count / len(sequence)) * 100
    except ZeroDivisionError:
        print("Cannot calculate at content")
        return "Unknown"
    return at_percent

#(Extra) Function to Determine GC Content---------------------------------------------------
def gc_content(sequence):
    g_count = 0
    c_count = 0

    for nuc in sequence:
        if nuc == "G":
            g_count = g_count + 1
        if nuc == "C":
            c_count = c_count + 1
    gc_count = g_count + c_count
#----------------EXCEPTION
    try:
        gc_percent = (gc_count / len(sequence)) * 100
    except Exception as e:
        print("Cannot calculate GC content:", e)
        return "Unknown"
    return gc_percent

#(Extra) Function to Determine Palindrome Status-------------------------------------------
def palindrome_status(sequence):
    palindrome = True

    for i in range(0, len(sequence) // 2):
        corresponding_nuc = len(sequence) - i - 1

        if sequence[i] != complement(sequence[corresponding_nuc]):
            palindrome = False
            break
    return palindrome