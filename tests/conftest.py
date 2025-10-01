"""
Pytest configuration and fixtures for LymphoSeq tests.
"""

import pytest
import pandas as pd
import polars as pl
import numpy as np
from pathlib import Path
import tempfile


@pytest.fixture
def sample_immunoseq_data():
    """Create sample ImmunoSEQ-format data."""
    return pd.DataFrame({
        "nucleotide": [
            "TGTGCCAGCAGTTTGGTGGGGCTAACACTGATACGCAGTATTTT",
            "TGTGCCAGCAGTTTGGAGGGGGCTAACACTGATACGCAGTATTTT",
            "TGTGCCAGCAGCTTGGGGCAGGGCAACACCGAGGCATTCTTC",
        ],
        "aminoAcid": [
            "CASSLVGGANTDTQYF",
            "CASSLEGANTDTQYF",
            "CASSLGQGNTEAFF",
        ],
        "count (templates/reads)": [100, 50, 30],
        "frequencyCount (%)": [55.56, 27.78, 16.67],
        "vGeneName": ["TRBV2*01", "TRBV3*01", "TRBV6-1*01"],
        "dGeneName": ["TRBD1*01", "TRBD1*01", "TRBD1*01"],
        "jGeneName": ["TRBJ2-3*01", "TRBJ2-3*01", "TRBJ1-1*01"],
        "sequenceStatus": ["In", "In", "In"],
        "vFamilyName": ["TRBV2", "TRBV3", "TRBV6"],
        "dFamilyName": ["TRBD1", "TRBD1", "TRBD1"],
        "jFamilyName": ["TRBJ2", "TRBJ2", "TRBJ1"],
    })


@pytest.fixture
def sample_airr_data():
    """Create sample AIRR-standardized data."""
    return pd.DataFrame({
        "repertoire_id": ["sample1"] * 5,
        "junction_aa": [
            "CASSLVGGANTDTQYF",
            "CASSLEGANTDTQYF",
            "CASSLGQGNTEAFF",
            "CASSQPGQVYF",
            "CASSDTGQLYF",
        ],
        "junction": [
            "TGTGCCAGCAGTTTGGTGGGGCTAACACTGATACGCAGTATTTT",
            "TGTGCCAGCAGTTTGGAGGGGGCTAACACTGATACGCAGTATTTT",
            "TGTGCCAGCAGCTTGGGGCAGGGCAACACCGAGGCATTCTTC",
            "TGTGCCAGCAGCCAGCCGGGACAGGTGTATTTT",
            "TGTGCCAGCAGTGATACGGGACAGCTGTATTTT",
        ],
        "duplicate_count": [100, 50, 30, 20, 10],
        "duplicate_frequency": [0.476, 0.238, 0.143, 0.095, 0.048],
        "productive": [True, True, True, True, True],
        "v_call": ["TRBV2*01", "TRBV3*01", "TRBV6-1*01", "TRBV5*01", "TRBV7*01"],
        "d_call": ["TRBD1*01", "TRBD1*01", "TRBD1*01", "TRBD1*01", "TRBD1*01"],
        "j_call": ["TRBJ2-3*01", "TRBJ2-3*01", "TRBJ1-1*01", "TRBJ2-7*01", "TRBJ2-1*01"],
        "junction_aa_length": [16, 16, 14, 11, 11],
        "v_family": ["TRBV2", "TRBV3", "TRBV6", "TRBV5", "TRBV7"],
    })


@pytest.fixture
def sample_multi_repertoire_data():
    """Create sample data with multiple repertoires."""
    np.random.seed(42)

    repertoires = []
    for rep_id in ["sample1", "sample2", "sample3"]:
        n_seqs = 50
        rep_data = pd.DataFrame({
            "repertoire_id": [rep_id] * n_seqs,
            "junction_aa": [f"CASS{np.random.choice(['L', 'S', 'T', 'A'])}{i:02d}YF"
                           for i in range(n_seqs)],
            "junction": [f"TGT{''.join(np.random.choice(['A', 'C', 'G', 'T'], 30))}TTT"
                        for _ in range(n_seqs)],
            "duplicate_count": np.random.exponential(10, n_seqs).astype(int) + 1,
            "productive": [True] * n_seqs,
            "v_call": np.random.choice(["TRBV2*01", "TRBV3*01", "TRBV5*01"], n_seqs),
            "j_call": np.random.choice(["TRBJ2-1*01", "TRBJ2-3*01"], n_seqs),
        })

        # Calculate frequency
        total_count = rep_data["duplicate_count"].sum()
        rep_data["duplicate_frequency"] = rep_data["duplicate_count"] / total_count
        rep_data["junction_aa_length"] = rep_data["junction_aa"].str.len()

        repertoires.append(rep_data)

    return pd.concat(repertoires, ignore_index=True)


@pytest.fixture
def sample_10x_data():
    """Create sample 10X Genomics data with paired chains."""
    return pd.DataFrame({
        "sequence_id": ["cell1_1_1", "cell2_1_1", "cell3_1_1", "cell4_1_1", "cell5_1_1"],
        "cell_id": ["cell1", "cell2", "cell3", "cell4", "cell5"],
        "repertoire_id": ["sample1"] * 5,
        "tra_junction_aa": [
            "CAVNFGGATNKLIF",
            "CAVRDSNYQLIW",
            "CAASIGGSYIPTF",
            "CAVGDRGSALGRLHF",
            "CAADNFGNEKLTF",
        ],
        "trb_junction_aa": [
            "CASSLAPGTGGVNEQFF",
            "CASSLGQGNTEAFF",
            "CASSLGQEQYF",
            "CASSYSGLGGYEQYF",
            "CASSVGGNYNEQFF",
        ],
        "tra_junction": [
            "TGTGCTGTGAACTTCGGTGGGGCTACTAACAAACTGATCTTT",
            "TGTGCTGTGAGGGACAGCAACTACCAGCTCATCTGG",
            "TGTGCTGCCAGCATTGGGGGATCCTACATTCCCACCTTT",
            "TGTGCTGTGGGTGATAGAGGCAGTGCTCTAGGACGTCTACATTTT",
            "TGTGCTGCTGACAATTTCGGAAATGAAAAGCTGACCTTT",
        ],
        "trb_junction": [
            "TGTGCCAGCAGCTTGGCCCCGGGAACTGGGGGAGTCAATGAGCAGTTCTTC",
            "TGTGCCAGCAGCTTGGGGCAGGGCAACACCGAGGCATTCTTC",
            "TGTGCCAGCAGCTTGGGGCAGGAACAGTACTTC",
            "TGTGCCAGCAGTTACAGTGGTCTGGGGGGCTATGAACAGTACTTC",
            "TGTGCCAGCAGTGTGGGGGGCAACTACAATGAGCAGTTCTTC",
        ],
        "tra_v_call": ["TRAV12-2", "TRAV29/DV5", "TRAV23/DV6", "TRAV38-2/DV8", "TRAV25"],
        "trb_v_call": ["TRBV6-5", "TRBV6-1", "TRBV7-2", "TRBV29-1", "TRBV20-1"],
        "tra_j_call": ["TRAJ28", "TRAJ33", "TRAJ6", "TRAJ10", "TRAJ34"],
        "trb_j_call": ["TRBJ2-1", "TRBJ1-1", "TRBJ2-7", "TRBJ2-7", "TRBJ2-1"],
        "productive": [True] * 5,
    })


@pytest.fixture
def tmp_immunoseq_file(tmp_path, sample_immunoseq_data):
    """Create a temporary ImmunoSEQ file."""
    file_path = tmp_path / "test_sample.tsv"

    # Write header and data
    with open(file_path, 'w') as f:
        # Write header
        f.write('\t'.join(sample_immunoseq_data.columns) + '\n')

        # Write data rows
        for _, row in sample_immunoseq_data.iterrows():
            f.write('\t'.join(str(v) for v in row.values) + '\n')

    return file_path


@pytest.fixture
def tmp_10x_file(tmp_path):
    """Create a temporary 10X file."""
    file_path = tmp_path / "filtered_contig_annotations.csv"

    test_data = [
        "barcode,cdr3,v_gene,j_gene,chain,productive",
        "AAACCTGAGCAATCTC-1,CASSLVGGANTDTQYF,TRBV2,TRBJ2-3,TRB,True",
        "AAACCTGAGCAATCTC-1,CAVRDSSY KLIF,TRAV8-1,TRAJ53,TRA,True",
        "AAACCTGAGTAGGCTG-1,CASSLEGANTDTQYF,TRBV3,TRBJ2-3,TRB,True",
    ]

    with open(file_path, 'w') as f:
        f.write('\n'.join(test_data))

    return file_path


@pytest.fixture
def polars_airr_data(sample_airr_data):
    """Convert sample AIRR data to Polars format."""
    return pl.from_pandas(sample_airr_data)


@pytest.fixture
def sample_frequencies():
    """Create sample frequency distributions for statistical tests."""
    return {
        "equal": [0.25, 0.25, 0.25, 0.25],
        "unequal": [0.7, 0.2, 0.08, 0.02],
        "dominated": [0.95, 0.03, 0.01, 0.01],
    }


@pytest.fixture
def sample_gene_usage_data():
    """Create sample data for gene usage analysis."""
    return pd.DataFrame({
        "repertoire_id": ["sample1"] * 10,
        "v_call": [
            "TRBV2*01", "TRBV2*01", "TRBV3*01", "TRBV3*01", "TRBV5*01",
            "TRBV5*01", "TRBV7*01", "TRBV7*01", "TRBV7*01", "TRBV9*01",
        ],
        "j_call": [
            "TRBJ2-1*01", "TRBJ2-3*01", "TRBJ2-1*01", "TRBJ2-3*01", "TRBJ2-1*01",
            "TRBJ2-7*01", "TRBJ1-1*01", "TRBJ2-1*01", "TRBJ2-3*01", "TRBJ2-7*01",
        ],
        "duplicate_frequency": [0.15, 0.12, 0.10, 0.10, 0.09, 0.08, 0.08, 0.12, 0.08, 0.08],
    })


@pytest.fixture(scope="session")
def test_data_dir(tmp_path_factory):
    """Create a temporary directory for test data files."""
    return tmp_path_factory.mktemp("test_data")


# Markers for different test categories
def pytest_configure(config):
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests"
    )
    config.addinivalue_line(
        "markers", "unit: marks tests as unit tests"
    )
    config.addinivalue_line(
        "markers", "visualization: marks tests that generate visualizations"
    )
