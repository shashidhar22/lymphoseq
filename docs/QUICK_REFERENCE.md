# LymphoSeq Quick Reference Guide

**Version**: 0.1.0 | **Last Updated**: 2025-09-30

---

## 🚀 Installation

```bash
pip install lymphoseq
```

---

## 📥 Importing Data

```python
import lymphoseq as ls

# ImmunoSEQ
data = ls.read_immunoseq("path/to/data/")

# 10X Genomics
data_10x = ls.read_10x("filtered_contig_annotations.csv")

# MiXCR
data_mixcr = ls.read_mixcr("clones.txt")

# BGI (auto-detected)
data_bgi = ls.read_immunoseq("bgi_files/")
```

---

## 📊 Diversity Analysis

```python
# Calculate clonality
clonality = ls.clonality(data)

# Comprehensive diversity metrics
diversity = ls.diversity_metrics(data)

# Rarefaction curve
rarefaction = ls.rarefaction_curve(data)
```

---

## 🔍 Sequence Operations

```python
# Top sequences
top = ls.top_seqs(data, top=50)

# Productive sequences only
productive = ls.productive_seq(data)

# Unique sequences
unique = ls.unique_seqs(data)

# Remove specific sequences
filtered = ls.remove_seq(data, ["CASSLVG", "CASSLEG"])
```

---

## 🧬 10X Chain Merging

```python
# Merge paired chains
merged = ls.merge_chains(data_10x, separator=":")

# Now use with any bulk function
diversity = ls.diversity_metrics(merged)
top_clones = ls.top_seqs(merged, top=50)

# Split back if needed
split = ls.split_chains(merged)
```

---

## 🔬 Comparative Analysis

```python
from lymphoseq.analysis.comparative import (
    common_seqs, differential_abundance,
    clonal_relatedness, searchSeq
)

# Find common sequences
common = common_seqs(data, min_samples=2)

# Differential abundance
diff = differential_abundance(data,
    group1=["patient1", "patient2"],
    group2=["control1", "control2"])

# Clonal relatedness (Morisita index)
relatedness = clonal_relatedness(data)

# Search for specific sequence
found = searchSeq(data, sequence="CASSLVGGANTDTQYF")
```

---

## 🧬 Gene Usage

```python
from lymphoseq.analysis.genes import gene_freq, gene_pair_freq

# V gene frequency
v_genes = gene_freq(data, gene='v')

# J gene frequency
j_genes = gene_freq(data, gene='j')

# VJ pairing
vj_pairs = gene_pair_freq(data, top=10)
```

---

## 📈 Visualization

```python
# Clonality plot
fig = ls.plot_clonality(data)
fig.show()

# Top sequences
fig = ls.plot_top_seqs(data, top=20)
fig.show()

# Diversity comparison
fig = ls.plot_diversity(data)
fig.show()

# Lorenz curve
fig = ls.plot_lorenz_curve(data)
fig.show()

# Gene usage heatmap
fig = ls.plot_gene_usage(data)
fig.show()

# Venn diagram (2-3 samples)
fig = ls.common_seqs_venn(data,
    repertoire_ids=["sample1", "sample2"])
fig.show()

# Rarefaction curves
fig = ls.plot_rarefaction(data)
fig.show()
```

---

## 🗄️ Database Search

```python
# Search VDJdb, McPAS-TCR, IEDB
annotated = ls.search_db(data,
    databases="all",  # or ["vdjdb", "mcpas"]
    chain="trb")

# Search published sequences
published = ls.search_published(data)
```

---

## 💾 Export Results

```python
# Save as CSV
diversity.to_csv("diversity_metrics.csv", index=False)

# Save as Excel
diversity.to_excel("results.xlsx", index=False)

# Save plot as HTML (interactive)
fig.write_html("plot.html")

# Save plot as PNG
fig.write_image("plot.png", width=1200, height=800)

# Save plot as PDF
fig.write_image("plot.pdf")
```

---

## 🎨 Customizing Plots

```python
# Custom title and size
fig = ls.plot_clonality(data,
    title="My Custom Title",
    width=1000,
    height=700)

# Update layout
fig.update_layout(
    xaxis_title="Custom X Label",
    yaxis_title="Custom Y Label",
    font=dict(size=14)
)

# Change colors
fig.update_traces(marker_color='rgb(158,202,225)')

fig.show()
```

---

## ⚡ Performance Tips

```python
# Use Polars for large datasets
data = ls.read_immunoseq("path/", return_type="polars")

# Parallel processing
data = ls.read_immunoseq("path/",
    parallel=True,
    threads=4)

# Filter first for faster analysis
top_data = ls.top_seqs(data, top=1000)
diversity = ls.diversity_metrics(top_data)
```

---

## 🔧 Common Workflows

### Basic Analysis Pipeline
```python
import lymphoseq as ls

# 1. Import
data = ls.read_immunoseq("data/")

# 2. Analyze
diversity = ls.diversity_metrics(data)
clonality = ls.clonality(data)
top_clones = ls.top_seqs(data, top=50)

# 3. Visualize
fig1 = ls.plot_clonality(data)
fig2 = ls.plot_top_seqs(data, top=20)
fig1.show()
fig2.show()

# 4. Export
diversity.to_csv("diversity.csv")
fig1.write_html("clonality.html")
```

### 10X Analysis Pipeline
```python
import lymphoseq as ls

# 1. Import and merge
data_10x = ls.read_10x("filtered_contig_annotations.csv")
merged = ls.merge_chains(data_10x)

# 2. Analyze
diversity = ls.diversity_metrics(merged)
top_clones = ls.top_seqs(merged, top=50)

# 3. Search databases
annotated = ls.search_db(top_clones, chain="trb")

# 4. Visualize
fig = ls.plot_top_seqs(annotated, top=20)
fig.show()
```

### Comparative Analysis Pipeline
```python
import lymphoseq as ls
from lymphoseq.analysis.comparative import common_seqs

# 1. Import multiple samples
data = ls.read_immunoseq("data/")

# 2. Find common sequences
common = common_seqs(data, min_samples=2)

# 3. Create Venn diagram
fig = ls.common_seqs_venn(data,
    repertoire_ids=["patient1", "patient2", "control"])
fig.show()

# 4. Calculate relatedness
from lymphoseq.analysis.comparative import clonal_relatedness
similarity = clonal_relatedness(data)
```

---

## 🐛 Troubleshooting

### Import Errors
```python
# If module not found
pip install lymphoseq

# If specific function not found
import lymphoseq as ls
print(dir(ls))  # List all available functions
```

### Data Format Issues
```python
# Check column names
print(data.columns)

# Check if AIRR standardized
print(data[['junction_aa', 'duplicate_count', 'repertoire_id']].head())
```

### Performance Issues
```python
# Use Polars backend
data = ls.read_immunoseq("path/", return_type="polars")

# Or filter data first
small_data = ls.top_seqs(data, top=10000)
```

### Visualization Not Showing
```python
# Make sure to call .show()
fig = ls.plot_clonality(data)
fig.show()  # Required!

# Or save directly
fig.write_html("plot.html")
```

---

## 📚 Resources

- **Tutorials**: `examples/LymphoSeq_Tutorial.ipynb`
- **10X Guide**: `examples/10X_Analysis_Example.ipynb`
- **Documentation**: https://lymphoseq.readthedocs.io
- **GitHub**: https://github.com/shashidhar22/lymphoseq
- **Issues**: https://github.com/shashidhar22/lymphoseq/issues

---

## 🔍 Function Index

### Data Import
- `read_immunoseq()` - ImmunoSEQ files
- `read_10x()` - 10X Genomics files
- `read_mixcr()` - MiXCR files

### Diversity
- `clonality()` - Calculate clonality
- `diversity_metrics()` - Comprehensive metrics
- `rarefaction_curve()` - Rarefaction analysis
- `common_sequences()` - Shared sequences

### Sequence Operations
- `top_seqs()` - Top sequences
- `productive_seq()` - Filter productive
- `unique_seqs()` - Unique sequences
- `remove_seq()` - Remove sequences
- `merge_chains()` - Merge 10X chains ⭐
- `split_chains()` - Split chains ⭐

### Visualization
- `plot_clonality()` - Clonality plots
- `plot_diversity()` - Diversity plots
- `plot_top_seqs()` - Top sequences
- `plot_lorenz_curve()` - Lorenz curves
- `plot_gene_usage()` - Gene usage heatmap
- `common_seqs_venn()` - Venn diagrams
- `plot_rarefaction()` - Rarefaction curves
- `plot_track()` - Clone tracking
- `plot_similarity()` - Similarity heatmap

### Database
- `search_db()` - Search databases
- `search_published()` - Search literature
- `get_vdjdb_stats()` - VDJdb statistics

---

## 💡 Pro Tips

1. **Start with top_seqs()** to speed up analysis on large datasets
2. **Use Polars backend** (`return_type="polars"`) for datasets >1M sequences
3. **Save interactive plots** as HTML for easy sharing
4. **Check AIRR compliance** with `data.columns` before analysis
5. **Use parallel processing** for multiple files
6. **Filter productive sequences** first for cleaner results
7. **Export intermediate results** to avoid re-computation
8. **Customize plot dimensions** for presentations (width/height parameters)

---

**Last Updated**: 2025-09-30
**Version**: 0.1.0
