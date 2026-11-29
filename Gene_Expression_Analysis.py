#Gene Expression Analysis

#Section 1: Extract Tar File to PyCharm folder (Inserted as reference for opening tarfile)---------------
#import tarfile
#with tarfile.open("rnaseq_counts.tar.gz" , "r:gz") as t:
    #t.extractall("AMPAR_Data_Analysis_Script")

#Section 2: Import modules ------------------------------------------------------------------------------
import os
import argparse

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import gseapy as gp
from sklearn.decomposition import PCA
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats

from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from adjustText import adjust_text

#Section 3: Read input files ---------------------------------------------------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--gene-id", required=True)
parser.add_argument("--gene-name", required=True)
parser.add_argument("--sample-id", required=True)
parser.add_argument("--condition", required=True)
parser.add_argument("--counts", required=True)
parser.add_argument("--metadata", required=True)
parser.add_argument("--gmt", required=True)
parser.add_argument("--reference", default=None)

#Section 4: Analysis Settings ----------------------------------------------------------------------------
parser.add_argument("--min-count", type=int, default=10)
parser.add_argument("--adj-pvalue", type=float, default=0.05)
parser.add_argument("--log-cutoff", type=float, default=1)
parser.add_argument("--pca-genes", type=int, default=500)
parser.add_argument("--heatmap-genes", type=int, default=50)
parser.add_argument("--gsea-min", type=int, default=15)
parser.add_argument("--gsea-max", type=int, default=500)
parser.add_argument("--gsea-perm", type=int, default=1000)
parser.add_argument("--gsea-seed", type=int, default=42)
parser.add_argument("--gsea-cutoff", type=float, default=0.25)
parser.add_argument("--gsea-plot-terms", type=int, default=10)
parser.add_argument("--volcano-labels", type=int, default=10)
parser.add_argument("--dpi", type=int, default=300)
args = parser.parse_args()

if args.sample_id == args.condition or args.gene_id == args.gene_name:
    parser.error("ID and annotation/condition columns must be distinct")
if not 0 < args.adj_pvalue <=1 or not 0<= args.gsea_cutoff <=1:
    parser.error("Invalid significance threshold")
if args.min_count < 0 or args.log_cutoff < 0 or args.gsea_min < 1 or args.gsea_max < args.gsea_min:
    parser.error("Invalid count, fold change or gene-set size setting")
if min(args.pca_genes, args.heatmap_genes, args.gsea_perm, args.dpi, args.gsea_plot_terms) < 1 or args.volcano_labels < 0 or args.gsea_seed < 0:
    parser.error("Invalid plotting or permutation setting")

#Section 5: Create and name results file ---------------------------------------------------------------
output = os.path.splitext(os.path.basename(args.counts))[0] + "_results"
os.makedirs(output, exist_ok=True)

#Section 6: Load gene counts file ----------------------------------------------------------------------
raw_counts = pd.read_csv(args.counts, sep='\t')
missing_columns = {args.gene_id, args.gene_name} - set(raw_counts.columns) # Find required gene annotation columns that are absent
if missing_columns:
    raise ValueError(f"The counts file is missing column(s): {missing_columns}")
if raw_counts[args.gene_id].duplicated().any(): # Check for repeated IDs
    raise ValueError("Duplicate gene IDs in the counts file")
gene_names = raw_counts.set_index(args.gene_id)[args.gene_name] # Create gene ID to gene symbol lookup Series
counts = raw_counts.drop(columns=args.gene_name).set_index(args.gene_id).T # Remove symbols, index by gene ID and transpose to samples by genes
counts = counts.apply(pd.to_numeric)
if not np.isfinite(counts.to_numpy()).all():
    raise ValueError ("Counts contain missing values")
if (counts < 0).any().any():
    raise ValueError("Counts contain negative values")
counts = counts.round().astype(int) # Round estimated counts and convert them to integers for PyDEseq2

#Section 7: Load sample conditions file ---------------------------------------------------------------
metadata = pd.read_csv(args.metadata, sep='\t', dtype=str)
missing_columns = {args.sample_id, args.condition} - set(metadata.columns)
if missing_columns:
    raise ValueError(f"The metadata file is missing column(s): {missing_columns}")
metadata = metadata[[args.sample_id, args.condition]].copy() # keep only sample ID and condition columns in a copy
metadata = metadata.rename(columns={args.condition: "condition"})
metadata = metadata.apply(lambda column: column.str.strip())
if metadata.isna().any().any() or (metadata == "").any().any():
    raise ValueError("The metadata file is missing sample IDs or conditions")
metadata = metadata.set_index(args.sample_id) # Set sample IDs are the metadata row index
if metadata.index.has_duplicates or set(metadata.index) != set(counts.index):
    raise ValueError("Duplicate or mismatched sample IDs in the metadata file")
metadata = metadata.loc[counts.index] # Reorder metadata rows to match the counts matrix

#Section 8: Identify all treatment groups against the reference ---------------------------------------------------
conditions = metadata["condition"].drop_duplicates().tolist()
reference = args.reference
if len(conditions) < 2 or reference not in conditions: # Require at least two groups and a valid reference
    raise ValueError(f"Provide a valid reference among {conditions}, with at least two groups")
treatments = [condition for condition in conditions if condition !=reference] # Collect all nonreference conditions as treatment groups
condition_order = [reference] + treatments # Place the reference first in the condition ordering
metadata["condition"] = pd.Categorical(metadata["condition"], categories=condition_order) # Encode conditions as categorical values with the specified categories
colors = dict(zip(condition_order, sns.color_palette("husl", len(condition_order))))
print(metadata["condition"].value_counts())

#Section 9: Differential expression with PyDESeq2 --------------------------------------------------
counts = counts.loc[:, counts.sum(axis=0) >= args.min_count]
if min(counts.shape) < 2 or len(counts) <= len(conditions):
    raise ValueError("Insufficient genes or residual degrees of freedom")
print("Genes retained:", counts.shape[1])
dds = DeseqDataSet(counts=counts, metadata=metadata, design="~condition") # initialize PyDESeq2 dataset with condition as design factor
dds.deseq2() # Fit DESeq2 model, including normalization and dispersion estimation
norm = pd.DataFrame(dds.layers["normed_counts"], index=dds.obs_names, columns=dds.var_names) # Extract size-factor-normalized countrs w/sample and gene labels
log_counts = np.log2(norm+1)

all_results={}
all_significant={}
comparison_folders={}
for number, treated in enumerate(treatments,start=1):
    comparison = f"{treated} vs {reference}"
    folder = os.path.join(output, f"comparison_{number:02d}")
    os.makedirs(folder, exist_ok=True)
    print(f"Comparison {number}: {comparison}")
    with open(os.path.join(folder, "comparison.txt"), "w", encoding="utf-8") as handle:
        handle.write(comparison + "\n")
    stats = DeseqStats(dds, contrast=["condition", treated, reference])
    stats.summary() # Run the contrast statistics and print summary
    results = stats.results_df.copy()
    results.insert(0, args.gene_name, gene_names.reindex(results.index))
    results.to_csv(os.path.join(folder, "pydeseq2_results.tsv"), sep='\t')
    sig = results[results["padj"] < args.adj_pvalue].sort_values("padj") # Select genes below adjusted p-value cutoff and sort by padj
    sig.to_csv(os.path.join(folder, "pydeseq2_significant_genes.tsv"), sep='\t')
    print("Significant genes:", len(sig))

    all_results[treated] = results
    all_significant[treated] = sig
    comparison_folders[treated] = folder

#Section 10: PCA Analysis -------------------------------------------------------------------------
top_genes = log_counts.var(axis=0).nlargest(args.pca_genes).index
if len(top_genes) < 2:
    raise ValueError("PCA requires at least two genes")
pca = PCA(n_components=2) # Initialize PCA with two principal components
coordinates = pca.fit_transform(log_counts[top_genes])
pca_table = pd.DataFrame(coordinates, index=norm.index, columns = ["PC1", "PC2"])
pca_table["condition"] = metadata["condition"]
pca_table.to_csv(os.path.join(output, "pca_coordinates.tsv"), sep='\t')
plt.figure(figsize=(9,7))
for condition in condition_order:
    group = pca_table[pca_table["condition"] == condition]
    plt.scatter(group["PC1"], group["PC2"], label=condition, color=colors[condition], s=65)
texts=[]
for sample, row in pca_table.iterrows(): # Iterate over sample IDs and PCA coordinates
    texts.append(plt.text(row["PC1"], row["PC2"], sample, fontsize=8))
variance = pca.explained_variance_ratio_ * 100
plt.xlabel(f"PC1 ({variance[0]:.1f}% variance)")
plt.ylabel(f"PC2 ({variance[1]:.1f}% variance)")
plt.title("PCA of normalize RNA-seq expression: all conditions")
plt.legend(title="Condition")
plt.margins(0.18)
plt.tight_layout()
if texts:
    adjust_text(texts, x=pca_table["PC1"].to_numpy(), y=pca_table["PC2"].to_numpy(),
                expand=(1.5, 2.0), force_text=(0.5, 0.8), force_static=(0.8, 1.0),
                force_pull=(0.01, 0.01), min_arrow_len=0, iter_lim=1000, arrowprops=dict(arrowstyle="-", color="gray", lw=0.5))
plt.savefig(os.path.join(output, "pca_plot.png"), dpi=args.dpi)
plt.close()

#Section 11: Heatmap Analysis --------------------------------------------------------------------
for treated in treatments:
    comparison = f"{treated} vs {reference}"
    folder = comparison_folders[treated]
    sig = all_significant[treated]
    samples = metadata.index[metadata["condition"].isin([reference,treated])] # Select samples belonging to reference or current treatment
    samples = metadata.loc[samples].sort_values("condition").index
    if len(sig) >=2:
        heat_genes = sig.head(args.heatmap_genes).index
        heat_title = "Top significant genes"
    else:
        heat_genes = log_counts.loc[samples].var(axis=0).nlargest(args.heatmap_genes).index
        heat_title = "Most variable genes (not selected by significance)"
    heat = log_counts.loc[samples, heat_genes].T # Extract log-normalized expression and transpose to genes by samples
    heat = heat.loc[heat.std(axis=1) > 0]
    if len(heat) >=2:
        heat = heat.sub(heat.mean(axis=1), axis=0).div(heat.std(axis=1),axis=0)
        heat.to_csv(os.path.join(folder, "heatmap_zscores.tsv"), sep='\t')
        heat.index = [str(gene_names.get(g)) if pd.notna(gene_names.get(g)) and str(gene_names.get(g)).strip() else str(g) for g in heat.index]
        sample_colors=metadata.loc[samples, "condition"].astype(str).map(colors)
        grid = sns.clustermap(heat, cmap="vlag", center=0, col_cluster=False, col_colors=sample_colors,
                              xticklabels=True, yticklabels=True,figsize=(10,max(7, len(heat) * 0.23)),
                              cbar_kws={"label": "Gene-wise z-score"})
        grid.ax_heatmap.set(xlabel="RNA-seq sample", ylabel="Gene symbol")
        grid.ax_heatmap.tick_params(axis="x", labelrotation=45, labelsize=8)
        grid.ax_heatmap.tick_params(axis="y", labelsize=8)
        grid.fig.suptitle(f"{heat_title}: {comparison}", fontsize=18, fontweight="bold", y=1.08)
        grid.ax_col_dendrogram.legend(handles=[Patch(color=colors[c], label=c) for c in [reference,treated]], title="Condition", loc="center", ncol=2)
        grid.savefig(os.path.join(folder, "heatmap_plot.png"), dpi=args.dpi, bbox_inches="tight")
        plt.close(grid.fig)
    else:
        print("Heatplot skipped: fewer than two variable genes")

#Section 12: Volcano Plot ----------------------------------------------------------------------
for treated in treatments:
    comparison = f"{treated} vs. {reference}"
    folder = comparison_folders[treated]
    results = all_results[treated]
    volcano = results.dropna(subset=["padj", "log2FoldChange"]).copy()
    volcano["neg_log10_padj"] = -np.log10(volcano["padj"].clip(lower=1e-300))
    up = (volcano["padj"] < args.adj_pvalue) & (volcano["log2FoldChange"] >= args.log_cutoff) # Identity significantly higher-expression genes meeting fold-change cutoff
    down = (volcano["padj"] < args.adj_pvalue) & (volcano["log2FoldChange"] <= -args.log_cutoff) & ~up
    other = ~(up|down)
    plt.figure(figsize=(8,6))
    for mask, color, label in [(other, "lightgray", "Other genes"), (up, "red", f"Higher in {treated}"), (down, "blue", f"Lower in {treated}")]:
        plt.scatter(volcano.loc[mask, "log2FoldChange"], volcano.loc[mask, "neg_log10_padj"], s=8, color=color, label=f"{label} ({mask.sum()})")
    up_texts=[]
    down_texts=[]
    for mask, texts in [(up, up_texts), (down, down_texts)]:
        for gene, row in volcano.loc[mask].nsmallest(args.volcano_labels, "padj").iterrows():
            label = row[args.gene_name] if pd.notna(row[args.gene_name]) and str(row[args.gene_name]).strip() else gene
            texts.append(plt.text(row["log2FoldChange"], row["neg_log10_padj"],
                                  str(label), fontsize=9, ha="left" if texts is up_texts else "right"))
    plt.axhline(-np.log10(args.adj_pvalue), linestyle="--", color="gray")
    for cutoff in [-args.log_cutoff, args.log_cutoff]:
        plt.axvline(cutoff, linestyle="--", color="gray")
    plt.xlabel(f"log2 fold change ({comparison})")
    plt.ylabel("-log10 adjusted p-value")
    plt.title(f"Differential gene expression: {comparison}")
    plt.legend(title="Expression category")
    plt.margins(0.15)
    plt.tight_layout()
    if up_texts:
            adjust_text(up_texts, expand=(1.5,2.0), force_text=(0.5, 0.8),
                        only_move={"text": "x+y", "static": "x+y", "explode": "x+y", "pull": "xy"},
                        arrowprops=dict(arrowstyle="-", color="gray", lw=0.5))
    if down_texts:
            adjust_text(down_texts, expand=(1.5,2.0), force_text=(0.5, 0.8),
                        only_move={"text": "x-y", "static": "x-y", "explode": "x-y", "pull": "xy"},
                        arrowprops=dict(arrowstyle="-", color="gray", lw=0.5))
    plt.savefig(os.path.join(folder, "volcano_plot.png"), dpi=args.dpi, bbox_inches="tight")
    plt.close()

#Section 13: GSEA Analysis --------------------------------------------------------------------
all_gsea_results = {}
for treated in treatments:
    comparison = f"{treated} vs. {reference}"
    folder = comparison_folders[treated]
    results = all_results[treated]
    rank_data = results.dropna(subset=[args.gene_name, "stat"]).copy()
    rank_data[args.gene_name] = rank_data[args.gene_name].astype(str).str.strip()
    rank_data = rank_data[(rank_data[args.gene_name] != "") & np.isfinite(rank_data["stat"])]
    rank_data["abs_stat"] = rank_data["stat"].abs() # Calculate absolute Wald statistics for duplicate-symbol resolution
    rank_data = rank_data.sort_values("abs_stat", ascending=False).drop_duplicates(args.gene_name)
    ranked = rank_data.set_index(args.gene_name)["stat"].sort_values(ascending=False)
    ranked.to_csv(os.path.join(folder, "gsea_ranked_genes.rnk"), sep='\t', header=False)
    gsea = gp.prerank(rnk=ranked, gene_sets=args.gmt, min_size=args.gsea_min,
                  max_size=args.gsea_max, permutation_num=args.gsea_perm, seed=args.gsea_seed,
                  outdir=os.path.join(folder, "gsea_plots"), no_plot=True)
    gsea_results = gsea.res2d.copy()
    for column in ["NES", "FDR q-val"]:
        gsea_results[column] = pd.to_numeric(gsea_results[column], errors="coerce")
    gsea_results = gsea_results.sort_values("FDR q-val")
    gsea_results.to_csv(os.path.join(folder, "gsea_results.tsv"), sep='\t', index=False)
    print(f"GSEA sets with FDR < {args.gsea_cutoff}:", (gsea_results["FDR q-val"] < args.gsea_cutoff).sum())

    all_gsea_results[treated] = gsea_results

#Section 14: GSEA Lollipop Plot --------------------------------------------------------------------
for treated in treatments:
    comparison = f"{treated} vs. {reference}"
    folder = comparison_folders[treated]
    gsea_results = all_gsea_results[treated]
    plot_data = gsea_results.dropna(subset=["NES", "FDR q-val"]).copy()
    plot_data = plot_data[plot_data["NES"] !=0]
    plot_data = plot_data[plot_data["FDR q-val"] < args.gsea_cutoff]
    plot_data["Direction"] = np.where(plot_data["NES"] > 0, treated, reference)
    plot_data["Count"] = plot_data["Lead_genes"].fillna("").apply(lambda genes: len([g for g in str(genes).split(";") if g.strip()]))
    plot_data = plot_data.groupby("Direction", sort=False).head(args.gsea_plot_terms).sort_values("NES")
    if plot_data.empty:
        print("GSEA plot skipped: no valid enrichment scores")
        continue
    y=np.arange(len(plot_data))

    scale = 300 / max(1, plot_data["Count"].max())
    plt.figure(figsize=(13, max(5, len(plot_data) * 0.35)))
    plt.hlines(y, 0, plot_data["NES"], color="black", linewidth=1.2)
    dots = plt.scatter(plot_data["NES"], y, s=plot_data["Count"] * scale, c=plot_data["FDR q-val"],
                       cmap="viridis", zorder=3)
    plt.yticks(y, plot_data["Term"].str.replace("_", " "), fontsize=8) # Display gene-set names with underscores replaced by spaces
    plt.axvline(0, color="gray", linewidth=1)
    limit = max(abs(plot_data["NES"])) * 1.25
    plt.xlim(-limit, limit)
    plt.text(0.25, 1.01, reference, transform=plt.gca().transAxes, ha="center")
    plt.text(0.75, 1.01, treated, transform=plt.gca().transAxes, ha="center")
    plt.xlabel("Normalized enriched score (NES)")
    plt.ylabel("Gene Set")
    plt.suptitle(f"Gene set enrichment analysis: {comparison}")
    plt.gca().set_axisbelow(True)
    plt.grid(alpha=0.2)
    plot_axes = plt.gca()
    plt.colorbar(dots, ax=plot_axes, label="FDR q-value", pad=0.04)
    plt.sca(plot_axes)
    counts_legend = sorted(set([int(plot_data["Count"].min()), int(plot_data["Count"].median()), int(plot_data["Count"].max())]))
    handles = [Line2D([], [], marker="o", linestyle="none", color="black", markersize=np.sqrt(n * scale), label=str(n)) for n in counts_legend]
    plt.legend(handles=handles, title="Leading-edge genes", loc="upper left", bbox_to_anchor=(1.25, 0.5))
    plt.tight_layout()
    plt.savefig(os.path.join(folder, "gsea_lollipop_plot.png"), dpi=args.dpi, bbox_inches="tight")
    plt.close()

print("Finished. Results saved in:", os.path.abspath(output))