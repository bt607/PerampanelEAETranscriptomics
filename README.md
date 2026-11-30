# **Transcriptomic Effects of Perampanel in Experimental Autoimmune Encephalomyelitis**

## Project Overview
This project investigates gene expression changes associated with AMPA receptor inhibition by perampanel in mice with experimental autoimmune encephalomyelitis (EAE). Raw RNA-seq reads were processed using nf-core/rnaseq on SDSC Expanse, followed by differential expression and gene set enrichment analysis using Python in PyCharm.

## Reference Publication

Wasser, B., Ecker, M., Hanuscheck, N., Ellwardt, E., Gärtner, Y., Engeroff, K., Domingues, M., Grünewald, B., Oshaghi, M., Wollnitzke, P., Schroeter, C. B., Schmidt, M. H. H., Muthuraman, M., Levkau, B., Winter, Y., Meuth, S. G., Nitsch, R., von Engelhardt, J., Bittner, S., & Zipp, F. (2025). AMPAR inhibition lowers S1P in human blood and improves murine autoimmune neuroinflammation by blocking T cell egress from lymph nodes. Science translational medicine, 17(802), eads6434. https://doi.org/10.1126/scitranslmed.ads6434

## Data
* GEO: GSE249326
* Organism: _Mus musculus_ (SJL)
* Tissue: Inguinal lymph node lymphocytes
* Sequencing: Paired-end bulk RNA-seq (3 biological replicates per condition)

| Condition  | SRA Accession | NCBI Link |
|------------|---------------|-----------|
| Control    | SRR27146357   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146357&display=metadata       |
| Control    | SRR27146356   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146356&display=metadata       |
| Control    | SRR27146355   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146355&display=metadata         |
| Perampanel | SRR27146354   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146354&display=metadata         |
| Perampanel | SRR27146353   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146353&display=metadata         |
| Perampanel | SRR27146352   |  https://www.ncbi.nlm.nih.gov/Traces/?view=run_browser&acc=SRR27146352&display=metadata         |

## Computational Workflow

<img width="3000" height="2100" alt="Computational_Workflow" src="https://github.com/user-attachments/assets/49064ea4-edd1-4eb0-ab31-253bdab3b982" />

## Repository Layout

```text
PerampanelEAETranscriptomics/
├── README.md
├── Gene_Expression_Analysis.py (main.py)
├── Documents/
│   └── Expanse_Troubleshooting_Summary.docx
├── Data/
│   ├── Sample_Conditions.txt (metadata)
│   ├── salmon.merged.gene_counts.tsv (gene counts per [SRR] sample)
│   ├── Extra_Data/
│   │   └── (Additional Salmon data)
│   └── m5_mouse.gmt (GSEA reference genome)
└── Results/
    └── comparison_01/
        ├── PCA/
        │   ├── pca_plot.png
        │   └── pca_coordinates.tsv
        ├── Heatmap/
        │   ├── heatmap_plot.png
        │   └── heatmap_zscores.tsv
        ├── Volcano/
        │   └──  volcano_plot.png 
        ├── GSEA/
        │   ├── gsea_lollipop_plot.png
        │   ├── gsea_ranked_genes.rnk
        │   └── gsea_results.tsv
        ├── Extra/
        │    └── (Additional GSEA data)
        └── PyDESeq2/
            ├── pydeseq2_results.tsv
            └── pydeseq2_significant_genes.tsv
```

## 1. RNA-seq Processing (Expanse HPC)
Download six paired-end SRA runs and prepare "samplesheet.csv" with sample identifiers, FASTQ paths and library strandedness according to the nf-core/rnaseq documentation: https://nf-co.re/rnaseq/3.26.0/

| Software/Reference   | Version/Setting                    |
|----------------------|------------------------------------|
| Nextflow             | 25.04.8                            |
| nf-core/rnaseq       | 3.26.0                             |
| FastQC               | 0.12.1                             |
| Trim Galore          | 2.1.0                              |
| STAR                 | 2.7.11b                            |
| Salmon               | 1.10.3                             |
| MultiQC              | 1.33                               |
| Mouse Reference      | GRCm38 (mm10), Ensembl release 102 |
| Scheduler/Containers | Slurm/Singularity                  |

### Pipeline Execution
```bash
nextflow run nf-core/rnaseq \
  -r 3.26.0 \
  -resume \
  -profile singularity \
  -c expanse_rnaseq.config \
  --input samplesheet.csv \
  --outdir results/rnaseq \
  --aligner star_salmon \
  --fasta references/GRCm38/Mus_musculus.GRCm38.dna.primary_assembly.fa.gz \
  --gtf references/GRCm38/Mus_musculus.GRCm38.102.gtf.gz \
  --save_reference
```
The pipeline performs read quality control, adaptor trimming, STAR alignment, Salmon quantification and MultiQC reporting.

### Transfer Gene Counts
From the pipeline launch directory, archive the required count matrix:
```bash
tar -czf ~/rnaseq_counts.tar.gz \
  results/rnaseq/star_salmon/salmon.merged.gene_counts.tsv
```
Download the archive and extract the count matrix locally.

## 2. Gene Expression Analysis (Python)
### Dependencies
```bash
python -m pip install numpy pandas seaborn matplotlib scikit-learn pydeseq2 gseapy adjustText
```
### Input Arguments

| Argument    | Description                                              |
|-------------|----------------------------------------------------------|
| --counts    | Tab-separated gene count matrix                          |
| --metadata  | Tab-separated sample metadata                            |
| --gmt       | Mouse gene set collection (GMT)                          |
| --gene-id   | Gene ID column                                           |
| --gene-name | Gene symbol column                                       |
| --sample-id | Sample ID column                                         |
| --condition | Experimental condition column                            |
| --reference | Reference condition (required for successfull execution) |

### Optional Arguments

| Argument          | Default | Description                                          |
|-------------------|---------|------------------------------------------------------|
| --min-count       | 10      | Minimm total count per gene                          |
| --adj-pvalue      | 0.05    | Ajusted p-value threshold                            |
| --log-cutoff      | 1       | Absolute log2 fold-change threshold for volcano plot |
| --pca-genes       | 500     | Number of most variable genes for PCA                |
| --heatmap-genes   | 50      | Number of genes for heatmap                          |
| --gsea-min        | 15      | Minimum gene set size                                |
| --gsea-max        | 500     | Maximum gene set size                                |
| --gsea-perm       | 1000    | GSEA permutations                                    |
| --gsea-seed       | 42      | GSEA random seed                                     |
| --gsea-cutoff     | 0.25    | GSEA FDR threshold                                   |
| --gsea-plot-terms | 10      | Maximum plotted terms per direction                  |
| --volcano-labels  | 10      | Maximum labeled genes per direction                  |
| --dpi             | 300     | Figure resolution                                    |

### Running the Script
Enter the following arguments in the Parameters field using PyCharm's Run/Debug Configuration. 
```text
--counts salmon.merged.gene_counts.tsv --metadata Sample_Conditions.txt --gmt m5_mouse.gmt  --gene-id gene_id --gene-name gene_name --sample-id sample_id --condition condition --reference control
```
Optional arguments can be appended to override the defaults listed above. The script validates sample identifiers, transposes the gene count matrix and rounds estimated counts to integers. TPM values are not used.

### Analysis and Output
The script fits a PyDESeq2 model (~condition) and calculate contrasts for each treatment against the reference.

| Analysis                            | Output                                                            |
|-------------------------------------|-------------------------------------------------------------------|
| Differential Gene Expression        | Complete results and genes passing the adjusted p-value threshold |
| Principal Component Analsysi (PCA)  | PCA plot and sample coordinates                                     |
| Hierarchical Clustering             | Clustered heatmap and gene-wise z-scores                          |
| Volcano Plot                        | Visualization of differential gene expression                     |
| Gene Set Enrichment Analysis (GSEA) | Lollipop plot, ranked genes and enrichment statistics             |

PCA is performed across all experimental conditions, while the remaining analyses are performed separately for each treatment versus reference comparison. Additional treatment groups generate numbered comparison directories (comparison_02, comparison_03, etc.). Heatmap and GSEA plot generation depends on sufficient variable genes and qualifying enrichment results, respectively.

GSEA also generates a report, gene sets, ranked data and execution logs within each comparison directory. These auxiliary files are included under the PerampanelEAETranscriptomics/Results/comparison_01/Extra file path.

Disclaimer: Portions of the code in this repository were generated or refined with the assistance of AI tools (e.g., Claude, ChatGPT). All AI-assisted outputs have been reviewed, tested, and verified by human maintainers for accuracy and functionality. The project creator takes full accountability for the codebase. Always be aware of AI hallucinations.
