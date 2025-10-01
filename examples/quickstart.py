#!/usr/bin/env python3
"""
LymphoSeq Quick Start Example

This script demonstrates basic usage of the LymphoSeq Python package
for analyzing AIRR-seq data.
"""

import lymphoseq as ls
import polars as pl
import pandas as pd
from pathlib import Path


def main():
    """Run the quickstart example."""
    print("🧬 LymphoSeq Python - Quick Start Example")
    print("=" * 50)

    # Example 1: Create sample data
    print("\n📊 Creating sample AIRR-seq data...")
    sample_data = create_sample_data()
    print(f"Created sample data with {len(sample_data)} sequences")
    print(sample_data.head())

    # Example 2: Calculate diversity metrics
    print("\n📈 Calculating diversity metrics...")
    diversity_results = ls.clonality(sample_data)
    print("Diversity metrics:")
    print(diversity_results)

    # Example 3: Find common sequences
    print("\n🔍 Finding common sequences...")
    common_seqs = ls.common_sequences(sample_data, min_samples=2)
    if len(common_seqs) > 0:
        print(f"Found {len(common_seqs)} common sequences:")
        print(common_seqs.head())
    else:
        print("No common sequences found (expected with random data)")

    # Example 4: Create visualizations
    print("\n📊 Creating visualizations...")
    try:
        clonality_plot = ls.plot_clonality(diversity_results)
        print("Clonality plot created successfully")

        # Save plot
        output_dir = Path("lymphoseq_example_output")
        output_dir.mkdir(exist_ok=True)
        clonality_plot.write_html(output_dir / "clonality_plot.html")
        print(f"Plot saved to {output_dir}/clonality_plot.html")

    except Exception as e:
        print(f"Note: Visualization requires plotly: {e}")

    print("\n✅ Quick start example completed!")
    print("For more examples, see the documentation at:")
    print("https://lymphoseq.readthedocs.io")


def create_sample_data():
    """Create sample AIRR-seq data for demonstration."""
    import numpy as np
    np.random.seed(42)

    # Sample repertoire data
    repertoires = ["patient_001", "patient_002", "control_001"]

    sequences = []
    for rep in repertoires:
        n_seqs = np.random.randint(50, 150)
        for i in range(n_seqs):
            # Generate realistic-looking CDR3 sequences
            cdr3_core = np.random.choice([
                "CASSLVG", "CASSLEG", "CASSQPG", "CASSDTG", "CASSAPG",
                "CASSYTG", "CASSLKG", "CASSFRG", "CASSLPG", "CASSIRG"
            ])

            sequences.append({
                "repertoire_id": rep,
                "sequence_id": f"{rep}_{i:04d}",
                "junction_aa": f"{cdr3_core}ANTDTQYF",
                "junction": "TGTGCCAGCAGT" + "A" * np.random.randint(10, 30) + "TTT",
                "duplicate_count": max(1, int(np.random.exponential(10))),
                "productive": True,
                "locus": "TRB",
                "v_call": np.random.choice(["TRBV2*01", "TRBV3*01", "TRBV5*01"]),
                "j_call": np.random.choice(["TRBJ2-1*01", "TRBJ2-3*01", "TRBJ1-1*01"]),
                "d_call": np.random.choice(["TRBD1*01", "TRBD2*01", ""]),
            })

    return pd.DataFrame(sequences)


if __name__ == "__main__":
    main()