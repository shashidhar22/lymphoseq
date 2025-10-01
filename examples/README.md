# LymphoSeq Examples and Tutorials

This directory contains example notebooks and scripts demonstrating how to use LymphoSeq for analyzing T-cell and B-cell receptor repertoire sequencing data.

## 📚 Available Tutorials

### 1. [LymphoSeq_Tutorial.ipynb](LymphoSeq_Tutorial.ipynb) - **Main Tutorial**
**Comprehensive introduction to LymphoSeq functionality**

Topics covered:
- Importing data from multiple platforms
- Diversity analysis (clonality, Shannon entropy, Simpson index)
- Top clone analysis
- Comparing repertoires across samples
- Gene usage analysis (V/D/J genes)
- Sequence filtering and manipulation
- Working with 10X Genomics data
- Database annotation
- Advanced visualizations
- Exporting results

**Best for**: First-time users, comprehensive overview

**Time**: 30-45 minutes

### 2. [10X_Analysis_Example.ipynb](10X_Analysis_Example.ipynb) - **10X Genomics Focus**
**Specialized tutorial for single-cell 10X VDJ data**

Topics covered:
- Understanding 10X paired chain structure
- Merging alpha and beta chains
- Single-cell diversity analysis
- Visualizing paired TCR clones
- Gene pairing analysis
- Comparing 10X vs bulk sequencing
- Best practices for 10X analysis

**Best for**: Users working with 10X Genomics single-cell data

**Time**: 20-30 minutes

### 3. [Visualization_Gallery.ipynb](Visualization_Gallery.ipynb) - **Complete Visualization Reference** ⭐ NEW
**Comprehensive showcase of all LymphoSeq plotting functions**

Topics covered:
- All diversity visualizations (clonality, Lorenz curves, multi-metric)
- Clonal abundance plots
- Repertoire overlap visualizations (Venn diagrams, shared sequences)
- Gene usage analysis plots
- Sampling depth assessment (rarefaction curves)
- Clone tracking across samples
- Customization tips and export options

**Best for**: Users wanting to explore all visualization options, publication-quality figures

**Time**: 30-40 minutes

**Mirrors**: R LymphoSeq2 vignettes

### 4. [quickstart.py](quickstart.py) - **Quick Start Script**
**Simple Python script for quick analysis**

A minimal example for rapid testing and basic analysis.

**Best for**: Quick testing, integration into pipelines

**Time**: 5 minutes

---

## 🚀 Getting Started

### Prerequisites

Install LymphoSeq:
```bash
pip install lymphoseq
```

For Jupyter notebooks:
```bash
pip install jupyter plotly pandas numpy
```

### Running the Tutorials

#### Option 1: Jupyter Notebook (Interactive)
```bash
cd examples/
jupyter notebook
# Click on LymphoSeq_Tutorial.ipynb
```

#### Option 2: JupyterLab (Modern Interface)
```bash
cd examples/
jupyter lab
# Open LymphoSeq_Tutorial.ipynb
```

#### Option 3: VS Code
- Open VS Code
- Install "Jupyter" extension
- Open `.ipynb` file
- Click "Run All" or run cells individually

#### Option 4: Python Script
```bash
cd examples/
python quickstart.py
```

---

## 📖 Tutorial Quick Reference

### By Use Case

| Use Case | Tutorial | Level |
|----------|----------|-------|
| **First time using LymphoSeq** | LymphoSeq_Tutorial.ipynb | Beginner |
| **ImmunoSEQ data** | LymphoSeq_Tutorial.ipynb §1-6 | Beginner |
| **10X single-cell data** | 10X_Analysis_Example.ipynb | Intermediate |
| **All visualizations** | Visualization_Gallery.ipynb | Beginner |
| **Diversity metrics** | LymphoSeq_Tutorial.ipynb §2 | Beginner |
| **Comparing samples** | LymphoSeq_Tutorial.ipynb §4 | Intermediate |
| **Gene usage patterns** | LymphoSeq_Tutorial.ipynb §5 | Intermediate |
| **Publication figures** | Visualization_Gallery.ipynb | Intermediate |
| **Database annotation** | LymphoSeq_Tutorial.ipynb §8 | Advanced |
| **Quick pipeline integration** | quickstart.py | Beginner |

### By Data Type

| Data Source | Tutorial | Notes |
|-------------|----------|-------|
| **Adaptive ImmunoSEQ** | LymphoSeq_Tutorial.ipynb | Standard workflow |
| **10X Genomics VDJ** | 10X_Analysis_Example.ipynb | Paired chains |
| **MiXCR** | LymphoSeq_Tutorial.ipynb §1.2 | Import examples |
| **BGI IR-SEQ** | LymphoSeq_Tutorial.ipynb §1.2 | Auto-detected |
| **Synthetic data** | Both tutorials | Generated examples |

---

## 🎯 Learning Path

### Beginner Path (2-3 hours)
1. Start with `LymphoSeq_Tutorial.ipynb` sections 1-3
2. Understand data import and diversity basics
3. Try modifying parameters
4. Export and save results

### Intermediate Path (4-5 hours)
1. Complete `LymphoSeq_Tutorial.ipynb` fully
2. Explore `10X_Analysis_Example.ipynb` if using 10X data
3. Try with your own data
4. Customize visualizations

### Advanced Path (1-2 days)
1. Master both tutorials
2. Explore advanced features:
   - Multiple sequence alignment
   - Phylogenetic analysis
   - Database searches
   - Custom analysis pipelines
3. Integrate into existing workflows
4. Contribute examples

---

## 💡 Tips for Success

### Working with Your Own Data

Replace the synthetic data sections with:

```python
# For ImmunoSEQ
data = ls.read_immunoseq("path/to/your/data/")

# For 10X Genomics
data = ls.read_10x("path/to/filtered_contig_annotations.csv")

# For MiXCR
data = ls.read_mixcr("path/to/clones.txt")
```

### Common Patterns

#### Basic Analysis Pipeline
```python
import lymphoseq as ls

# 1. Import
data = ls.read_immunoseq("data/")

# 2. Analyze
diversity = ls.diversity_metrics(data)
top_clones = ls.top_seqs(data, top=50)

# 3. Visualize
fig = ls.plot_clonality(data)
fig.show()

# 4. Export
diversity.to_csv("results.csv")
```

#### 10X Analysis Pipeline
```python
import lymphoseq as ls

# 1. Import and merge
data_10x = ls.read_10x("filtered_contig_annotations.csv")
merged = ls.merge_chains(data_10x)

# 2. Analyze
diversity = ls.diversity_metrics(merged)

# 3. Visualize
fig = ls.plot_top_seqs(merged, top=50)
fig.show()
```

### Performance Tips

- **Large datasets (>1M sequences)**: Use `return_type="polars"` for better performance
- **Multiple files**: Use parallel processing with `parallel=True`
- **Memory constraints**: Process files individually and combine results
- **Visualization**: Reduce `top` parameter for faster plotting

### Troubleshooting

| Problem | Solution |
|---------|----------|
| Import errors | `pip install lymphoseq` |
| Jupyter not found | `pip install jupyter` |
| Plots not showing | Ensure `fig.show()` is called |
| Memory errors | Reduce dataset size or use `top_seqs()` |
| Column errors | Check data format matches expected platform |

---

## 📊 Example Data

The tutorials include synthetic data generation for:
- TCR repertoires (TRB focus)
- 10X paired TRA/TRB chains
- Multiple sample comparisons
- Various clonality distributions

### Getting Real Example Data

Public TCR/BCR datasets:
- **VDJdb**: https://vdjdb.cdr3.net/
- **ImmunoSEQ**: https://clients.adaptivebiotech.com/pub/
- **10X Datasets**: https://www.10xgenomics.com/datasets

---

## 🔧 Customization Examples

### Custom Color Schemes
```python
fig = ls.plot_clonality(data)
fig.update_traces(marker_color='rgb(158,202,225)')
fig.show()
```

### Custom Titles and Labels
```python
fig = ls.plot_top_seqs(
    data,
    top=20,
    title="My Custom Title",
    width=1200,
    height=800
)
fig.update_layout(
    xaxis_title="Custom X Label",
    yaxis_title="Custom Y Label"
)
fig.show()
```

### Save Figures
```python
# Save as HTML (interactive)
fig.write_html("my_plot.html")

# Save as static image
fig.write_image("my_plot.png", width=1200, height=800)

# Save as PDF
fig.write_image("my_plot.pdf")
```

---

## 📝 Creating Your Own Examples

Want to contribute an example? Great! Here's how:

1. **Create a new notebook**: `My_Analysis_Example.ipynb`
2. **Follow the structure**:
   - Clear markdown explanations
   - Runnable code cells
   - Expected outputs shown
   - Comments in code
3. **Test thoroughly**: Ensure it runs start-to-finish
4. **Add to this README**: Update the tutorials list
5. **Submit a pull request**: Share with the community!

### Example Template
```python
"""
# My Analysis Tutorial

Description of what this tutorial covers.

## Prerequisites
- List requirements
- Expected input data

## Steps
1. Import data
2. Process
3. Visualize
4. Export
"""

import lymphoseq as ls
# Your tutorial code here
```

---

## 🆘 Getting Help

### Resources
- **Documentation**: https://lymphoseq.readthedocs.io
- **GitHub Issues**: https://github.com/shashidhar22/lymphoseq/issues
- **API Reference**: https://lymphoseq.readthedocs.io/api/
- **AIRR Mappings**: [../docs/AIRR_FIELD_MAPPINGS.md](../docs/AIRR_FIELD_MAPPINGS.md)

### Common Questions

**Q: Can I use LymphoSeq with BCR data?**
A: Yes! While examples focus on TCR, all functions work with BCR data (IGH, IGK, IGL chains).

**Q: How do I handle very large datasets?**
A: Use Polars backend (`return_type="polars"`), process files individually, or use `top_seqs()` first.

**Q: Can I analyze longitudinal data?**
A: Yes! Use `plot_track()` for clone tracking across timepoints.

**Q: How do I compare case vs control groups?**
A: Use `differential_abundance()` and `clonal_relatedness()` functions.

**Q: Can I integrate with R/Seurat/Scanpy?**
A: Yes! Export to CSV and import into other tools, or use pandas/polars interoperability.

---

## 🎓 Citation

If you use LymphoSeq in your research, please cite:

```
Ravishankar, S. et al. (2025). LymphoSeq: A Python toolkit for AIRR-seq analysis.
```

---

## 📜 License

All examples are provided under the MIT License. Feel free to use, modify, and share!

---

## 🤝 Contributing

We welcome contributions! Ideas for new examples:
- BCR repertoire analysis
- Clonal tracking over time
- Integration with scRNA-seq
- Machine learning applications
- Clinical diagnostics workflows
- Vaccine response analysis

See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines.

---

**Last Updated**: 2025-09-30
**LymphoSeq Version**: 0.1.0
