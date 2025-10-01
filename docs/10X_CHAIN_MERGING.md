# 10X Chain Merging Guide

## Overview

The `merge_chains()` function allows you to merge alpha and beta chains from 10X Genomics single-cell data into a format compatible with bulk repertoire analysis functions.

## Background

10X Genomics data contains paired alpha (TRA) and beta (TRB) chains from individual cells. Each row typically represents a single chain, with columns like:
- `tra_junction_aa` - Alpha chain CDR3 amino acid sequence
- `trb_junction_aa` - Beta chain CDR3 amino acid sequence
- `tra_v_call` - Alpha chain V gene
- `trb_v_call` - Beta chain V gene
- etc.

To use this data with standard bulk analysis functions (like `clonality()`, `diversity_metrics()`, etc.), we need to merge the paired chains into single sequences.

## Basic Usage

```python
import lymphoseq as ls

# Read 10X data
data_10x = ls.read_10x("path/to/10x_data/")

# Merge chains
merged = ls.merge_chains(data_10x)

# Now use with bulk analysis functions
clonality_score = ls.clonality(merged)
diversity = ls.diversity_metrics(merged)
top_seqs = ls.top_seqs(merged, top=100)

# Visualize
fig = ls.plot_clonality(merged)
fig.show()
```

## How It Works

The function combines alpha and beta chains by:

1. **Joining sequences**: Concatenates `tra_junction_aa` and `trb_junction_aa` with a separator (default: `:`)
   - Input: `tra_junction_aa="CAVNFGGATNKLIF"`, `trb_junction_aa="CASSLAPGTGGVNEQFF"`
   - Output: `junction_aa="CAVNFGGATNKLIF:CASSLAPGTGGVNEQFF"`

2. **Merging gene calls**: Combines V and J gene calls from both chains
   - Input: `tra_v_call="TRAV12-2"`, `trb_v_call="TRBV6-5"`
   - Output: `v_call="TRAV12-2:TRBV6-5"`

3. **Aggregating (optional)**: Groups identical merged sequences and counts them
   - Creates `duplicate_count` and `duplicate_frequency` columns
   - Compatible with all bulk analysis functions

## Function Parameters

```python
merge_chains(
    data: Union[pl.DataFrame, pd.DataFrame],
    repertoire_id: Optional[str] = None,
    separator: str = ":",
    keep_chain_columns: bool = False,
    aggregate: bool = True,
)
```

### Parameters

- **data**: DataFrame containing 10X data with TRA/TRB columns
- **repertoire_id**: Optional repertoire ID to filter (processes all by default)
- **separator**: String to join alpha and beta sequences (default: `":"`)
- **keep_chain_columns**: Keep original `tra_*` and `trb_*` columns (default: `False`)
- **aggregate**: Group identical sequences and count them (default: `True`)

## Examples

### Example 1: Basic Merging

```python
# Read 10X data
data_10x = ls.read_10x("filtered_contig_annotations.csv")

# Simple merge with default settings
merged = ls.merge_chains(data_10x)

print(merged.columns)
# ['junction_aa', 'repertoire_id', 'junction', 'v_call', 'j_call',
#  'duplicate_count', 'duplicate_frequency', 'productive', ...]

# Check merged sequences
print(merged[["junction_aa", "v_call", "duplicate_count"]].head())
```

### Example 2: Custom Separator

```python
# Use semicolon as separator
merged = ls.merge_chains(data_10x, separator=";")

# Result: "CAVNFGGATNKLIF;CASSLAPGTGGVNEQFF" instead of "CAVNFGGATNKLIF:CASSLAPGTGGVNEQFF"
```

### Example 3: Keep Original Chain Columns

```python
# Keep the original tra_* and trb_* columns
merged = ls.merge_chains(data_10x, keep_chain_columns=True)

print(merged.columns)
# Includes both merged columns AND original chain columns:
# ['junction_aa', 'tra_junction_aa', 'trb_junction_aa',
#  'v_call', 'tra_v_call', 'trb_v_call', ...]
```

### Example 4: No Aggregation

```python
# Don't aggregate - keep all individual cells
merged = ls.merge_chains(data_10x, aggregate=False)

# Each row still represents a single cell
# Useful if you want to track cell barcodes
print(merged[["cell_id", "junction_aa", "duplicate_count"]].head())
```

### Example 5: Full Analysis Pipeline

```python
import lymphoseq as ls

# 1. Read 10X data
data_10x = ls.read_10x("vdj_data/")

# 2. Merge chains
merged = ls.merge_chains(data_10x)

# 3. Calculate diversity metrics
diversity = ls.diversity_metrics(merged)
print(diversity)

# 4. Get top sequences
top = ls.top_seqs(merged, top=50)

# 5. Search for known antigens
annotated = ls.search_db(top, databases="all", chain="trb")
print(annotated[annotated["antigen"].notna()])

# 6. Visualize
fig1 = ls.plot_clonality(merged)
fig1.show()

fig2 = ls.plot_top_seqs(top)
fig2.show()

# 7. Compare with other samples
data_bulk = ls.read_immunoseq("bulk_data/")
combined = ls.common_seqs([merged, data_bulk])
fig3 = ls.plot_common_seqs(combined)
fig3.show()
```

## Reverse Operation: Split Chains

You can split merged sequences back into separate alpha and beta chains:

```python
# Merge chains
merged = ls.merge_chains(data_10x)

# Split back to separate chains
split = ls.split_chains(merged)

# Now you have tra_junction_aa and trb_junction_aa columns again
print(split[["tra_junction_aa", "trb_junction_aa", "junction_aa"]].head())
```

## Output Format

The merged DataFrame contains:

### Standard Columns (compatible with bulk functions)
- `junction_aa`: Merged CDR3 amino acid sequence (TRA:TRB)
- `junction`: Merged CDR3 nucleotide sequence (TRA:TRB)
- `v_call`: Merged V gene calls (TRAV:TRBV)
- `j_call`: Merged J gene calls (TRAJ:TRBJ)
- `repertoire_id`: Sample identifier
- `duplicate_count`: Number of times this sequence appears
- `duplicate_frequency`: Fraction of total sequences
- `productive`: Productive status (True/False)
- `junction_aa_length`: Length of merged amino acid sequence
- `junction_length`: Length of merged nucleotide sequence

### Optional Columns (if keep_chain_columns=True)
- `tra_junction_aa`, `trb_junction_aa`: Original alpha/beta sequences
- `tra_junction`, `trb_junction`: Original alpha/beta nucleotides
- `tra_v_call`, `trb_v_call`: Original V gene calls
- `tra_j_call`, `trb_j_call`: Original J gene calls
- `cell_id`: Cell barcode (if not aggregated)

## Compatibility

The merged data is fully compatible with all LymphoSeq analysis functions:

### Analysis Functions
- `clonality()` - Calculate clonality scores
- `diversity_metrics()` - Shannon entropy, Simpson index, Gini coefficient
- `common_sequences()` - Find sequences shared between samples
- `rarefaction_curve()` - Generate rarefaction curves

### Comparative Analysis
- `common_seqs()` - Identify common sequences
- `differential_abundance()` - Compare abundances
- `clonal_relatedness()` - Calculate Morisita index
- `searchSeq()` - Search for specific sequences
- `mergeSeqs()` - Merge multiple datasets

### Visualization
- `plot_clonality()` - Clonality plots
- `plot_diversity()` - Diversity metrics
- `plot_top_seqs()` - Top sequence abundance
- `plot_common_seqs()` - Common sequences
- All other visualization functions

### Database Search
- `search_db()` - Search VDJdb, McPAS-TCR, IEDB
- `search_published()` - Search published sequences

## Notes

1. **Separator Choice**: Use `:` (colon) by default, but you can use any separator that doesn't appear in your sequences

2. **Aggregation**: Usually you want `aggregate=True` (default) to count identical sequences, which is how bulk data works

3. **Missing Chains**: If a cell only has TRA or TRB (not both), the function will still merge them with an empty string for the missing chain

4. **Memory Efficiency**: For large datasets, aggregation reduces memory usage significantly by combining identical sequences

5. **Compatibility**: Works with both Polars and Pandas DataFrames, matching your input type

## Troubleshooting

### "Data does not appear to contain 10X chain columns"

This means your data is missing `tra_junction_aa` and `trb_junction_aa` columns. Make sure you:
1. Used `read_10x()` to read your data (not `read_immunoseq()`)
2. Your file is actually 10X format
3. The 10X parser created the paired chain columns

### Empty results after merging

Check that:
1. Your input data actually has valid sequences in `tra_junction_aa` and `trb_junction_aa`
2. The sequences aren't all null/empty
3. Your separator isn't present in the sequences themselves

### Analysis functions fail after merging

Ensure:
1. You used `aggregate=True` (default) to get `duplicate_count` and `duplicate_frequency`
2. Your merged data has a `productive` column (automatically added)
3. Your merged data has `repertoire_id` column

## Best Practices

1. **Always aggregate for bulk analysis**: Use default `aggregate=True`
   ```python
   merged = ls.merge_chains(data_10x)  # aggregate=True by default
   ```

2. **Keep chain columns for tracing**: If you need to trace back to original chains
   ```python
   merged = ls.merge_chains(data_10x, keep_chain_columns=True)
   ```

3. **Use consistent separators**: Stick with `:` across your analysis
   ```python
   merged = ls.merge_chains(data_10x, separator=":")  # default
   ```

4. **Filter before merging**: Remove low-quality cells/chains before merging
   ```python
   data_10x_filtered = data_10x.filter(pl.col("high_confidence") == True)
   merged = ls.merge_chains(data_10x_filtered)
   ```

5. **Document your workflow**: Keep track of merging parameters in your analysis scripts
   ```python
   # Parameters used for reproducibility
   SEPARATOR = ":"
   KEEP_CHAINS = False
   AGGREGATE = True

   merged = ls.merge_chains(
       data_10x,
       separator=SEPARATOR,
       keep_chain_columns=KEEP_CHAINS,
       aggregate=AGGREGATE
   )
   ```
