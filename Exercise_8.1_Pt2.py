#Exercise 8.1 - Part 2
import numpy as np #Import for data calculations
import pandas as pd #Import for processing adn organizing data
import matplotlib.pyplot as plt #Import for creating figure(s)
from sklearn.decomposition import PCA #Import for unsupervised machine learning
from pathlib import Path #Import for manipulating filesystem paths
from adjustText import adjust_text # Import for adjusting overlapping labels
import sys

#First Section
folder = Path(__file__).resolve().parent #Find the folder/location of script
df = pd.read_csv(folder / 'TPM_LiY_WT_excludeSpecials.tsv', sep='\t') #Read the tab-separated data file
expr = df.set_index('Name') #Use genes names for the row labels
expr = expr.apply(pd.to_numeric, errors='coerce').fillna(0) #Convert expression values to numbers, replace NaN values to 0

#Second Section
# Exclude the outlier identified in the initial PCA. [Comment provided by ChatGPT]
outlier = sys.argv[1] #Identity of outlier to remove from sample
if outlier not in expr.columns: #Checking if outlier not in sample
    raise ValueError(f'Outlier sample not found: {outlier}') #Return ValueError and stop program if outlier not found
expr = expr.drop(columns=[outlier]) #Remove the outlier column from expression data
if (expr < 0).any().any(): #Check if any values in the dataframe are negative
    raise ValueError('Negative TPM values detected') #Return ValueError if any negative values detected

#Third Section
# Retain genes with TPM >= 1 in at least 3 samples. [Comment provided by ChatGPT]
keep = (expr >= 1).sum(axis=1) >= 3 #Keep genes w/TPM >=1 in at least 3 samples
filtered = expr.loc[keep] #Select only genes that meet filtering requirement
X = np.log2(filtered.T + 1) #Apply log2 to transpose data, avoid taking the log of 0, and reduce the differences between TPM values
X = X - X.mean(axis=0) #Center the data by subtracting mean expression of data
pca = PCA(n_components=5, svd_solver='full') #Create PCA model to calculate 5 principal components
scores = pca.fit_transform(X) #Run PCA and determine principal component scores

#Fourth Section
result = pd.DataFrame(scores, index=X.index, columns=[f'PC{i}' for i in range(1,6)]) #Create a dataframe containing PCA results: data coordinates, sample names are row labels, five column names
result.insert(0, 'stage', ['L1' if '_L1_' in s else 'p18' for s in result.index]) #Add column identifying stage of sample(s)
result.insert(0, 'genotype', ['LiY' if s.startswith('LiY_') else 'WT' for s in result.index]) #Add column identifying genotype of sample(s)
result.index.name = 'sample' #Name the dataframe index
result.to_csv(folder / 'TPM_PCA_exclude_outlier_sample_scores.csv') #Save the PCA results to a CSV file
variance = pd.DataFrame({'PC':[f'PC{i}' for i in range(1,6)], 'variance_explained_percent':pca.explained_variance_ratio_*100}) #Create a dataframe containing variance explained by principal component
variance.to_csv(folder / 'TPM_PCA_exclude_outlier_variance_explained.csv', index=False) #Save the PCA variance explained results to CSV file
fig, ax = plt.subplots(figsize=(12,9)) #Create a figure & axe - figure size also determined
colors = {'WT':'#2468a0','LiY':'#e07a32'} #Set the colors for the wild type (WT) and LiY genotypes
markers = {'L1':'o','p18':'^'} #Set makers for the different L1 and P18 stages

#Fifth Section
labels = []  # Empty list for sample labels
for (genotype, stage), group in result.groupby(['genotype', 'stage']):  # Group samples by genotypes and samples
    ax.scatter(group.PC1, group.PC2, label=f'{genotype} {stage}', # Plot PC1 (x) against PC2 (y) for each group - Create group name for legend
                color=colors[genotype], marker=markers[stage],  # Set genotype colors - Set stage markers
                s=100, edgecolors='black', linewidths=.5)  # Set marker size - Set black outline around points - Set outline thickness
    for sample, row in group.iterrows():  # Loop through sample in group
        labels.append(ax.text(row.PC1, row.PC2, sample, fontsize=9))  # Add sample name  as coordinate label to store in list

#Sixth Section
ax.set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]*100:.1f}% variance)') #Set label for x-axis as PC1 and percent variance explained
ax.set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]*100:.1f}% variance)') #Set label for y-axis as PC2 and percent variance explained
ax.set_title('PCA excluding WT_p18_1 — log2(TPM + 1)') #Set title name (PCA analysis excluded outlier)
ax.legend(title='Genotype / stage') #Add legend identifying genotype and stage
adjust_text(labels,ax=ax,arrowprops=dict(arrowstyle='-', color='black', linewidth=0.5)) #Adjust label location to reduce overlap
ax.axhline(0, color='gray', linewidth=.5) #Add horizontal reference line at y = 0 (color gray, width 0.5)
ax.axvline(0, color='gray', linewidth=.5) #Add vertical reference line at x = 0 (color gray, width 0.5)
fig.tight_layout() #Layout figure so no labels cutoff
fig.savefig(folder / 'TPM_PCA_exclude_outlier_PC1_PC2.png', dpi=200) #Save plot as PNG image and set dpi (dots per inch)
plt.close(fig) #Close the plot

#Seventh Section
print(f'Genes retained: {keep.sum():,} / {len(keep):,}') #Print the number of genes after filtering
print(variance.to_string(index=False)) #Print variance explained by each principal component w/o row index numbers
print(result.groupby(['genotype','stage']).size()) #Print number of samples in each genotype and stage group
print(f'Excluded sample: {outlier}; samples retained: {len(result)}') #Print excluded sample ID and number of retained samples