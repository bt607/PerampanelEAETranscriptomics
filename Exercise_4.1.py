#Exercise 4.1

import sys
import csv
import statistics

data_sheet = sys.argv[1]
gene_info = sys.argv[2]

#Reading csv file--------------------------------------------------------------------
f = open(data_sheet)
column = csv.DictReader(f)

#Empty Variables----------------------------------------------------------------------
all_values = []
tumour_one_values = []
tumour_two_values = []

#Sorting Data in Columns--------------------------------------------------------------
for r in column:
    value = float(r[gene_info])
    all_values.append(value)

    if r["TUMOUR"] == "1":
        tumour_one_values.append(value)
    if r["TUMOUR"] == "2":
        tumour_two_values.append(value)

#Standard Deviation and Mean value calculations----------------------------------------
all_values_mean = statistics.mean(all_values)
all_values_std = statistics.stdev(all_values)

tumour_one_values_mean = statistics.mean(tumour_one_values)
tumour_one_values_std = statistics.stdev(tumour_one_values)

tumour_two_values_mean = statistics.mean(tumour_two_values)
tumour_two_values_std = statistics.stdev(tumour_two_values)

#Output results------------------------------------------------------------------------
print("The mean of ALL gene values is:", all_values_mean)
print("The standard deviation of ALL gene values is:", all_values_std)
print("The mean of Tumour (1) gene values is:", tumour_one_values_mean)
print("The standard deviation of Tumour (1) gene values is:", tumour_one_values_std)
print("The mean of Tumour (2) gene values is:", tumour_two_values_mean)
print("The standard deviation of Tumour (2) gene values is:", tumour_two_values_std)