#Exercise 5.3

import numpy as np
import pandas as pd

df = pd.read_csv("data.txt",sep='\t')

#Separation by TUMOUR Type-------------------------------
df1 = df[df.TUMOUR == 1]
df2 = df[df.TUMOUR == 2]

#Removing TUMOUR Column-----------------------------------
df1 = df1.drop(columns=['TUMOUR'])
df2 = df2.drop(columns=['TUMOUR'])

#Calculating mean and difference for each gene-----------
average1 = np.mean(df1, axis=0)
average2 = np.mean(df2, axis=0)

difference = average1 - average2

#Output Results------------------------------------------
print("Difference:", difference)