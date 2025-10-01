# New cells to add to the notebook for a complete visualization gallery

cells = [
    {
        "type": "markdown",
        "content": """## 11. Complete Visualization Gallery

LymphoSeq provides a comprehensive suite of visualization functions for exploring TCR/BCR repertoires. This section demonstrates all available plotting functions, mirroring the vignettes from R LymphoSeq2."""
    },
    {
        "type": "markdown",
        "content": """### 11.1 Diversity Visualizations

Multiple ways to visualize repertoire diversity and clonality."""
    },
    {
        "type": "code",
        "content": """# 1. Clonality bar plot
fig1 = ls.plot_clonality(
    clonality_results,
    title="Clonality Across Samples",
    width=800,
    height=500
)
fig1.show()

# 2. Multi-metric diversity comparison with subplots
fig2 = ls.plot_diversity(
    diversity_results,
    metrics=['clonality', 'gini_coefficient', 'unique_productive_sequences'],
    title="Multi-Metric Diversity Comparison",
    width=1000,
    height=600
)
fig2.show()

# 3. Lorenz curves for all samples
fig3 = ls.plot_lorenz_curve(
    tcr_data,
    title="Lorenz Curves - All Samples",
    width=800,
    height=600
)
fig3.show()"""
    },
    {
        "type": "markdown",
        "content": """### 11.2 Clonal Abundance Visualizations

Visualize the most abundant clones in your repertoires."""
    },
    {
        "type": "code",
        "content": """# 1. Top sequences stacked bar plot across all samples
fig = ls.plot_top_seqs(
    tcr_data,
    top=20,
    title="Top 20 Clones Across All Samples",
    width=1000,
    height=700
)
fig.show()

# 2. Top sequences for a single sample
patient1_only = tcr_data[tcr_data['repertoire_id'] == 'Patient1']
fig2 = ls.plot_top_seqs(
    patient1_only,
    top=15,
    title="Top 15 Clones in Patient 1",
    width=900,
    height=600
)
fig2.show()"""
    },
    {
        "type": "markdown",
        "content": """### 11.3 Repertoire Overlap Visualizations

Compare sequence sharing between samples using Venn diagrams and overlap plots."""
    },
    {
        "type": "code",
        "content": """# 1. Two-way Venn diagram
fig1 = ls.common_seqs_venn(
    tcr_data,
    repertoire_ids=['Patient1', 'Patient2'],
    title="Sequence Overlap: Patient 1 vs Patient 2",
    width=700,
    height=700
)
fig1.show()

# 2. Three-way Venn diagram
fig2 = ls.common_seqs_venn(
    tcr_data,
    repertoire_ids=['Patient1', 'Patient2', 'Healthy_Control'],
    title="Sequence Overlap: All Three Samples",
    width=800,
    height=800
)
fig2.show()

# 3. Common sequences abundance plot
if len(common_seqs) > 0:
    fig3 = ls.plot_common_seqs(
        tcr_data,
        min_samples=2,
        top_n=10,
        title="Top 10 Shared Sequences",
        width=900,
        height=600
    )
    fig3.show()
else:
    print("Not enough shared sequences for overlap plot")"""
    },
    {
        "type": "markdown",
        "content": """### 11.4 Gene Usage Visualizations

Analyze V, D, and J gene usage patterns across samples."""
    },
    {
        "type": "code",
        "content": """# 1. V gene usage frequency
v_genes = ls.gene_freq(tcr_data, gene='v')
fig1 = ls.plot_gene_usage(
    v_genes,
    top_n=10,
    title="Top 10 V Gene Usage",
    width=900,
    height=600
)
fig1.show()

# 2. J gene usage frequency
j_genes = ls.gene_freq(tcr_data, gene='j')
fig2 = ls.plot_gene_usage(
    j_genes,
    top_n=8,
    title="J Gene Usage Distribution",
    width=900,
    height=600
)
fig2.show()

# 3. Gene usage comparison across samples
print("\\nGene Usage Summary:")
print("=" * 70)
print(f"Total V genes detected: {v_genes['gene_name'].nunique()}")
print(f"Total J genes detected: {j_genes['gene_name'].nunique()}")
print(f"\\nMost used V gene: {v_genes.groupby('gene_name')['count'].sum().idxmax()}")
print(f"Most used J gene: {j_genes.groupby('gene_name')['count'].sum().idxmax()}")"""
    },
    {
        "type": "markdown",
        "content": """### 11.5 Sampling Depth Visualizations

Assess whether your sequencing depth is adequate to capture repertoire diversity."""
    },
    {
        "type": "code",
        "content": """# Rarefaction curves with confidence intervals
rarefaction = ls.rarefaction_curve(
    tcr_data,
    iterations=50,  # Increase for more stable estimates
    step_size=500
)

fig = ls.plot_rarefaction(
    rarefaction,
    show_ci=True,
    title="Rarefaction Analysis - Sampling Completeness",
    width=900,
    height=600
)
fig.show()

print("\\nInterpretation Guide:")
print("=" * 70)
print("✓ Plateauing curves indicate adequate sampling")
print("✓ Still-increasing curves suggest undersampling")
print("✓ Steeper curves indicate higher diversity")
print("✓ Compare curve endpoints to assess relative diversity")"""
    },
    {
        "type": "markdown",
        "content": """### 11.6 Clone Tracking Over Time/Conditions

Track specific clones across samples or time points."""
    },
    {
        "type": "code",
        "content": """# Track top clones across samples
# Get top 5 sequences from Patient1
top5_patient1 = ls.top_seqs(
    tcr_data[tcr_data['repertoire_id'] == 'Patient1'],
    top=5
)

print("Tracking Top 5 Patient1 Clones Across All Samples:")
print("=" * 70)

for idx, row in top5_patient1.iterrows():
    seq = row['junction_aa']
    print(f"\\nSequence: {seq}")
    print(f"  V gene: {row['v_call']}, J gene: {row['j_call']}")

    # Find this sequence in all samples
    matches = tcr_data[tcr_data['junction_aa'] == seq]
    for _, match in matches.iterrows():
        freq_pct = match['duplicate_frequency'] * 100
        print(f"  {match['repertoire_id']:20} freq: {freq_pct:6.3f}%")"""
    },
    {
        "type": "markdown",
        "content": """### 11.7 Summary of Available Visualizations

LymphoSeq provides the following visualization functions:

| Function | Purpose | Input Required |
|----------|---------|----------------|
| `plot_clonality()` | Bar chart of clonality values | Output from `clonality()` |
| `plot_diversity()` | Multi-metric comparison | Output from `diversity_metrics()` |
| `plot_lorenz_curve()` | Inequality visualization | Raw TCR data |
| `plot_top_seqs()` | Most abundant clones | Raw TCR data |
| `common_seqs_venn()` | 2-3 way Venn diagrams | Raw TCR data |
| `plot_common_seqs()` | Shared sequence abundances | Raw TCR data |
| `plot_gene_usage()` | V/D/J gene frequency bars | Output from `gene_freq()` |
| `plot_rarefaction()` | Sampling depth curves | Output from `rarefaction_curve()` |
| `plot_similarity()` | Repertoire similarity heatmap | Raw TCR data |
| `plot_differential()` | Volcano plot for DE analysis | Statistical comparison results |
| `plot_track()` | Track clones over time/conditions | Raw TCR data |

### Visualization Tips

**Interactive Features:**
- All plots are interactive Plotly figures
- Hover over data points for detailed information
- Click legend items to show/hide traces
- Use toolbar for zoom, pan, save, etc.

**Customization:**
```python
# All functions accept width/height parameters
fig = ls.plot_clonality(data, width=1200, height=800)

# Customize further with Plotly
fig.update_layout(font=dict(size=14))
fig.update_traces(marker=dict(size=10))
```

**Exporting:**
```python
# Save as interactive HTML
fig.write_html("figure.html")

# Save as static image (requires kaleido)
fig.write_image("figure.png", width=1200, height=800)
fig.write_image("figure.pdf")
```

**Publication Quality:**
- Use `width=1200, height=800` for high resolution
- Export as PDF or SVG for vector graphics
- Customize colors and fonts before export
- Consider colorblind-friendly palettes"""
    }
]

# Print summary
print("Visualization Gallery Structure:")
print("=" * 70)
for i, cell in enumerate(cells):
    print(f"{i+1}. {cell['type']:10} - {len(cell['content'])} chars")
print(f"\nTotal: {len(cells)} cells")
