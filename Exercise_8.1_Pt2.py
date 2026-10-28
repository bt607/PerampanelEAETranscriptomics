#Exercise 8.1 - Part 2

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from pathlib import Path

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / 'TPM_LiY_WT_excludeSpecials.tsv', sep='\t')
expr = df.set_index('Name')
expr = expr.apply(pd.to_numeric, errors='coerce').fillna(0)
# Exclude the outlier identified in the initial PCA.
outlier = 'WT_p18_1'
if outlier not in expr.columns:
    raise ValueError(f'Outlier sample not found: {outlier}')
expr = expr.drop(columns=[outlier])
if (expr < 0).any().any():
    raise ValueError('Negative TPM values detected')
# Retain genes with TPM >= 1 in at least 3 samples.
keep = (expr >= 1).sum(axis=1) >= 3
filtered = expr.loc[keep]
X = np.log2(filtered.T + 1)
X = X - X.mean(axis=0)
pca = PCA(n_components=5, svd_solver='full')
scores = pca.fit_transform(X)
result = pd.DataFrame(scores, index=X.index, columns=[f'PC{i}' for i in range(1,6)])
result.insert(0, 'stage', ['L1' if '_L1_' in s else 'p18' for s in result.index])
result.insert(0, 'genotype', ['LiY' if s.startswith('LiY_') else 'WT' for s in result.index])
result.index.name = 'sample'
result.to_csv(folder / 'TPM_PCA_no_outlier_sample_scores.csv')
variance = pd.DataFrame({'PC':[f'PC{i}' for i in range(1,6)], 'variance_explained_percent':pca.explained_variance_ratio_*100})
variance.to_csv(folder / 'TPM_PCA_no_outlier_variance_explained.csv', index=False)
fig, ax = plt.subplots(figsize=(9,7))
colors = {'WT':'#2468a0','LiY':'#e07a32'}
markers = {'L1':'o','p18':'^'}
for (genotype,stage), group in result.groupby(['genotype','stage']):
    ax.scatter(group.PC1, group.PC2, label=f'{genotype} {stage}', color=colors[genotype], marker=markers[stage], s=100, edgecolors='black', linewidths=.5)
    for sample, row in group.iterrows():
        ax.annotate(sample, (row.PC1,row.PC2), xytext=(4,4), textcoords='offset points', fontsize=7)
ax.set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]*100:.1f}% variance)')
ax.set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]*100:.1f}% variance)')
ax.set_title('PCA excluding WT_p18_1 — log2(TPM + 1)')
ax.legend(title='Genotype / stage')
ax.axhline(0, color='gray', linewidth=.5)
ax.axvline(0, color='gray', linewidth=.5)
fig.tight_layout()
fig.savefig(folder / 'TPM_PCA_no_outlier_PC1_PC2.png', dpi=200)
plt.close(fig)
print(f'Genes retained: {keep.sum():,} / {len(keep):,}')
print(variance.to_string(index=False))
print(result.groupby(['genotype','stage']).size())

print(f'Excluded sample: {outlier}; samples retained: {len(result)}')