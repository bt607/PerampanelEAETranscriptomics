#Exercise 7.3

from MyNucStuff import *
import sys
import seaborn as sns
import matplotlib.pyplot as plt

#DNA Sequence information-------------------
sequence = DNAseq()
sequence.read(sys.argv[1])

DNA = sequence.seq

#Lists of X-axis and Y-axis data------------
windows = []
gc_percentages = []

#Calculate %GC in 20-mer windows------------
for i in range (0, len(DNA) - 19):
    section = DNA[i:i+20]

    nuc_windows = DNAseq()
    nuc_windows.seq = section

    percent = nuc_windows.gc_content()

    window_label = "[" + str(i+1) + ":" + str(i+20) + "]"

    windows.append(window_label)
    gc_percentages.append(percent)

#Configuring and Showing Barplot-------------
plt.figure(figsize = (10,10))
sns.barplot(x=gc_percentages, y=windows, order=list(reversed(windows)), orient = "h", errorbar = None)

plt.xlabel("GC Content (%)")
plt.ylabel("20-mer DNA Window")
plt.title("GC Content of 20-mer Windows for DNA Sequence")
plt.xlim(0,100)

plt.show()