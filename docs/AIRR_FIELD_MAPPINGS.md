# AIRR Field Mappings Documentation

## Overview

LymphoSeq automatically converts platform-specific column names to standardized AIRR (Adaptive Immune Receptor Repertoire) format. This document describes the exact field mappings for each supported platform.

## Supported Platforms

### 1. ImmunoSEQ (Adaptive Biotechnologies)

#### Legacy Format (TRA, IGH, IGKL, older TRB files)

**Core Sequence Fields:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `nucleotide` | `sequence` | Full nucleotide sequence |
| `aminoAcid` | `junction_aa` | CDR3 amino acid sequence |
| `count` | `duplicate_count` | Number of templates/reads |
| `count (reads)` | `duplicate_count` | Number of reads (IGKL format) |
| `frequencyCount` | `duplicate_frequency` | Frequency percentage |
| `frequencyCount (%)` | `duplicate_frequency` | Frequency with % symbol (IGKL) |
| `cdr3Length` | `junction_length` | CDR3 length in nucleotides |

**V Gene Annotations:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vMaxResolved` | `v_call` | Best V gene call with allele (e.g., TRBV12-1*01) |
| `vFamilyName` | `v_family` | V gene family (e.g., TRBV12) |
| `vGeneName` | `v_gene` | V gene name (e.g., TRBV12-1) |
| `vGeneAllele` | `v_allele` | V gene allele (e.g., *01) |
| `vFamilyTies` | `v_score` | V family assignment score |
| `vGeneNameTies` | `v_identity` | V gene identity score |
| `vGeneAlleleTies` | `v_support` | V allele support score |

**D Gene Annotations:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `dMaxResolved` | `d_call` | Best D gene call with allele |
| `dFamilyName` | `d_family` | D gene family |
| `dGeneName` | `d_gene` | D gene name |
| `dGeneAllele` | `d_allele` | D gene allele |
| `dFamilyTies` | `d_score` | D family assignment score |
| `dGeneNameTies` | `d_identity` | D gene identity score |
| `dGeneAlleleTies` | `d_support` | D allele support score |

**J Gene Annotations:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `jMaxResolved` | `j_call` | Best J gene call with allele |
| `jFamilyName` | `j_family` | J gene family |
| `jGeneName` | `j_gene` | J gene name |
| `jGeneAllele` | `j_allele` | J gene allele |
| `jFamilyTies` | `j_score` | J family assignment score |
| `jGeneNameTies` | `j_identity` | J gene identity score |
| `jGeneAlleleTies` | `j_support` | J allele support score |

**Deletions and Insertions:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vDeletion` | `v_deletions` | Number of V gene deletions |
| `d5Deletion` | `d5_deletions` | Number of 5' D gene deletions |
| `d3Deletion` | `d3_deletions` | Number of 3' D gene deletions |
| `jDeletion` | `j_deletions` | Number of J gene deletions |
| `n1Insertion` | `np1_length` | Length of N1 insertion |
| `n2Insertion` | `np2_length` | Length of N2 insertion |

**Position Indices:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vIndex` | `v_start` | V gene start position |
| `n1Index` | `np1_start` | N1 insertion start position |
| `dIndex` | `d_start` | D gene start position |
| `n2Index` | `np2_start` | N2 insertion start position |
| `jIndex` | `j_start` | J gene start position |

**Quality and Status:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `estimatedNumberGenomes` | `umi_count` | Estimated number of genomes |
| `sequenceStatus` | `productive` | Sequence productivity status |
| `cloneResolved` | `productive` | Clone resolution status |
| `vOrphon` | `v_orphon` | V gene orphon status |
| `dOrphon` | `d_orphon` | D gene orphon status |
| `jOrphon` | `j_orphon` | J gene orphon status |
| `vFunction` | `v_functional` | V gene functional status |
| `dFunction` | `d_functional` | D gene functional status |
| `jFunction` | `j_functional` | J gene functional status |
| `fractionNucleated` | `c_call` | Fraction nucleated |

**IGH-Specific Fields (Somatic Hypermutation):**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vAlignLength` | `v_alignment_length` | V gene alignment length |
| `vAlignSubstitutionCount` | `v_mutations` | Number of V gene mutations |
| `vAlignSubstitutionIndexes` | `v_mutation_positions` | Positions of V gene mutations |
| `vAlignSubstitutionGeneThreePrimeIndexes` | `v_mutation_gene_positions` | Gene-relative mutation positions |
| `vSeqWithMutations` | `v_sequence_mutations` | V sequence with mutations marked |

#### Modern V3 Format (TRB_V3)

**Core Sequence Fields:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `bio_identity` | `sequence_id` | Unique sequence identifier |
| `rearrangement` | `sequence` | Full nucleotide sequence |
| `amino_acid` | `junction_aa` | CDR3 amino acid sequence |
| `frame_type` | `productive` | Reading frame status |
| `rearrangement_type` | `locus` | Receptor locus |
| `templates` | `duplicate_count` | Number of templates |
| `seq_reads` | `duplicate_count` | Number of sequence reads |
| `frequency` | `duplicate_frequency` | Frequency in sample |
| `productive_frequency` | `productive_frequency` | Productive frequency |
| `cdr3_length` | `junction_length` | CDR3 length |

**Gene Annotations (V3 Format):**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `v_family` | `v_family` | V gene family |
| `v_gene` | `v_gene` | V gene name |
| `v_allele` | `v_allele` | V gene allele |
| `d_family` | `d_family` | D gene family |
| `d_gene` | `d_gene` | D gene name |
| `d_allele` | `d_allele` | D gene allele |
| `j_family` | `j_family` | J gene family |
| `j_gene` | `j_gene` | J gene name |
| `j_allele` | `j_allele` | J gene allele |

**Deletions and Insertions (V3 Format):**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `v_deletions` | `v_deletions` | V gene deletions |
| `d5_deletions` | `d5_deletions` | 5' D gene deletions |
| `d3_deletions` | `d3_deletions` | 3' D gene deletions |
| `j_deletions` | `j_deletions` | J gene deletions |
| `n1_insertions` | `np1_length` | N1 insertion length |
| `n2_insertions` | `np2_length` | N2 insertion length |

### 2. BGI IR-SEQ

**Core Fields:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `nucleotide(CDR3 in lowercase)` | `junction` | CDR3 nucleotide sequence |
| `aminoAcid(CDR3 in lowercase)` | `junction_aa` | CDR3 amino acid sequence |
| `cloneCount` | `duplicate_count` | Clone count |
| `clonefrequency (%)` | `duplicate_frequency` | Clone frequency percentage |
| `CDR3Length` | `junction_length` | CDR3 length |

**Gene Calls:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vGene` | `v_call` | V gene call |
| `dGene` | `d_call` | D gene call |
| `jGene` | `j_call` | J gene call |

**Deletions and Insertions:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `vDeletion` | `v_deletions` | V gene deletions |
| `d5Deletion` | `d5_deletions` | 5' D gene deletions |
| `d3Deletion` | `d3_deletions` | 3' D gene deletions |
| `jDeletion` | `j_deletions` | J gene deletions |
| `vdInsertion` | `np1_length` | V-D insertion length |
| `djInsertion` | `np2_length` | D-J insertion length |
| `vjInsertion` | `np3_length` | V-J insertion length |

**Status:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `function` | `productive` | Functional status |
| `fuction` | `productive` | Functional status (BGI typo) |

### 3. 10X Genomics VDJ

**Core Fields:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `barcode` | `cell_id` | Cell barcode identifier |
| `contig_id` | `sequence_id` | Contig identifier |
| `cdr3` | `junction_aa` | CDR3 amino acid sequence |
| `cdr3_nt` | `junction` | CDR3 nucleotide sequence |
| `chain` | `locus` | Receptor chain (TRA, TRB, etc.) |
| `productive` | `productive` | Productivity status |

**Gene Calls:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `v_gene` | `v_call` | V gene call |
| `d_gene` | `d_call` | D gene call |
| `j_gene` | `j_call` | J gene call |
| `c_gene` | `c_call` | C gene call |

**Quality Metrics:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `is_cell` | `is_cell` | Cell classification |
| `high_confidence` | `high_confidence` | High confidence annotation |
| `full_length` | `full_length` | Full-length status |
| `reads` | `duplicate_count` | Number of reads |
| `umis` | `consensus_count` | Number of UMIs |
| `raw_clonotype_id` | `clone_id` | Raw clonotype identifier |

### 4. MiXCR

**Core Fields:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `cloneId` | `clone_id` | Clone identifier |
| `cloneCount` | `duplicate_count` | Clone count |
| `cloneFraction` | `duplicate_frequency` | Clone frequency |
| `targetSequences` | `sequence` | Target sequence |
| `aaSeqCDR3` | `junction_aa` | CDR3 amino acid sequence |
| `nSeqCDR3` | `junction` | CDR3 nucleotide sequence |

**Gene Annotations:**
| Original Column | AIRR Field | Description |
|----------------|------------|-------------|
| `allVHitsWithScore` | `v_call` | V gene hits with scores |
| `allDHitsWithScore` | `d_call` | D gene hits with scores |
| `allJHitsWithScore` | `j_call` | J gene hits with scores |
| `allCHitsWithScore` | `c_call` | C gene hits with scores |

## Usage Examples

### Reading ImmunoSEQ Data
```python
from lymphoseq.parsers.immunoseq_parser import read_immunoseq

# Read legacy format (TRA, IGH, IGKL)
tra_data = read_immunoseq("path/to/TRA/files/")

# Read modern V3 format (TRB_V3)
trb_data = read_immunoseq("path/to/TRB_V3/files/")

# All columns are automatically mapped to AIRR standard names
print(tra_data.columns)  # Shows AIRR field names like 'sequence', 'junction_aa', 'v_call'
```

### Reading BGI Data
```python
from lymphoseq.parsers.bgi_parser import read_bgi

bgi_data = read_bgi("path/to/BGI/files/")
print(bgi_data.columns)  # AIRR-standardized column names
```

### Reading 10X Data
```python
from lymphoseq.parsers.tenx_parser import read_10x

tenx_data = read_10x("path/to/10X/files/")
print(tenx_data.columns)  # AIRR-standardized column names
```

## AIRR Schema Compliance

All mapped data is fully compliant with the AIRR schema v1.4+ specification. The mapping process:

1. **Identifies platform** based on column names
2. **Maps columns** according to the tables above
3. **Adds missing AIRR fields** with appropriate defaults
4. **Validates data types** and formats
5. **Returns standardized DataFrame** ready for analysis

## Notes

- **Automatic Detection**: Platform detection is automatic based on column patterns
- **Comprehensive Coverage**: All major fields from each platform are mapped
- **Type Safety**: Data types are preserved and validated during conversion
- **Missing Fields**: AIRR fields not present in source data are added with appropriate defaults
- **Multiple Formats**: Each platform may have multiple file format variations, all supported

For more information on AIRR schema, visit: https://docs.airr-community.org/