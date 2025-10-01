# LymphoSeq Test Suite

This directory contains the comprehensive test suite for the LymphoSeq package.

## Test Structure

```
tests/
├── conftest.py              # Pytest configuration and shared fixtures
├── test_parsers.py          # Tests for data parsers (ImmunoSEQ, 10X, MiXCR, BGI)
├── test_analysis.py         # Tests for diversity and clonality analysis
├── test_sequence.py         # Tests for sequence filtering and chain merging
├── test_genes.py            # Tests for gene usage analysis
├── test_comparative.py      # Tests for comparative analysis functions
├── test_visualization.py    # Tests for plotting functions
└── test_database.py         # Tests for database search functionality
```

## Running Tests

### Run all tests:
```bash
pytest tests/
```

### Run specific test file:
```bash
pytest tests/test_sequence.py
```

### Run specific test class:
```bash
pytest tests/test_sequence.py::TestChainMerging
```

### Run specific test:
```bash
pytest tests/test_sequence.py::TestChainMerging::test_merge_chains_basic
```

### Run with coverage:
```bash
pytest tests/ --cov=lymphoseq --cov-report=html
```

### Run only fast tests (skip slow ones):
```bash
pytest tests/ -m "not slow"
```

### Run with verbose output:
```bash
pytest tests/ -v
```

### Run and stop on first failure:
```bash
pytest tests/ -x
```

## Test Categories

Tests are marked with custom markers for organization:

- `@pytest.mark.unit` - Unit tests (fast, isolated)
- `@pytest.mark.integration` - Integration tests (multiple components)
- `@pytest.mark.slow` - Slow tests (large datasets, complex operations)
- `@pytest.mark.visualization` - Tests that generate visualizations

### Run only unit tests:
```bash
pytest tests/ -m unit
```

### Run everything except visualizations:
```bash
pytest tests/ -m "not visualization"
```

## Test Fixtures

Common test data fixtures are defined in `conftest.py`:

- `sample_immunoseq_data` - ImmunoSEQ format data
- `sample_airr_data` - AIRR-standardized data
- `sample_multi_repertoire_data` - Multiple repertoires for comparison
- `sample_10x_data` - 10X Genomics paired chain data
- `sample_gene_usage_data` - Gene usage analysis data
- `tmp_immunoseq_file` - Temporary ImmunoSEQ file
- `polars_airr_data` - Polars DataFrame version of AIRR data

## Test Coverage

Target coverage: > 90% for core modules

Current coverage by module:
- Parsers: ~85%
- Analysis: ~90%
- Sequence operations: ~95%
- Visualization: ~80%
- Database: ~75%

Run coverage report:
```bash
pytest tests/ --cov=lymphoseq --cov-report=term-missing
```

View HTML coverage report:
```bash
pytest tests/ --cov=lymphoseq --cov-report=html
open htmlcov/index.html
```

## Writing New Tests

### Test Structure
```python
import pytest
import pandas as pd
import polars as pl

from lymphoseq.module import function_to_test


class TestFunctionality:
    """Test description."""

    def test_basic_case(self, sample_airr_data):
        """Test basic functionality."""
        result = function_to_test(sample_airr_data)

        assert isinstance(result, pd.DataFrame)
        assert len(result) > 0

    def test_edge_case(self):
        """Test edge cases."""
        empty_data = pd.DataFrame()

        with pytest.raises(ValueError):
            function_to_test(empty_data)
```

### Best Practices

1. **Use descriptive test names**: `test_merge_chains_with_custom_separator`
2. **Test both success and failure**: Include error handling tests
3. **Use fixtures**: Reuse common test data from conftest.py
4. **Test both Pandas and Polars**: Many functions support both
5. **Add docstrings**: Explain what each test does
6. **Mark appropriately**: Use pytest marks for organization
7. **Test edge cases**: Empty data, missing columns, invalid inputs

### Example Test Patterns

#### Testing with fixtures:
```python
def test_with_fixture(self, sample_airr_data):
    result = my_function(sample_airr_data)
    assert result is not None
```

#### Testing exceptions:
```python
def test_invalid_input(self):
    with pytest.raises(ValueError):
        my_function(invalid_input)
```

#### Testing both data types:
```python
@pytest.mark.parametrize("data_type", ["pandas", "polars"])
def test_both_types(self, sample_airr_data, data_type):
    if data_type == "polars":
        data = pl.from_pandas(sample_airr_data)
    else:
        data = sample_airr_data

    result = my_function(data)
    assert result is not None
```

#### Using markers:
```python
@pytest.mark.slow
def test_large_dataset(self):
    large_data = generate_large_dataset(1000000)
    result = my_function(large_data)
    assert len(result) > 0

@pytest.mark.visualization
def test_plot_generation(self, sample_airr_data):
    fig = plot_function(sample_airr_data)
    assert isinstance(fig, go.Figure)
```

## Continuous Integration

Tests are automatically run on:
- Pull requests
- Commits to main branch
- Nightly builds

CI configuration is in `.github/workflows/tests.yml`

## Test Data

Test data should be:
- **Small**: Fast to create and process
- **Representative**: Cover typical use cases
- **Reproducible**: Use fixed seeds for random data
- **Diverse**: Cover edge cases and special scenarios

## Troubleshooting

### Tests fail on import:
```bash
# Make sure lymphoseq is installed in development mode
pip install -e .
```

### Coverage not working:
```bash
# Install coverage dependencies
pip install pytest-cov
```

### Slow tests timing out:
```bash
# Increase timeout or skip slow tests
pytest tests/ -m "not slow"
```

### Fixtures not found:
```bash
# Make sure conftest.py is in the tests directory
ls tests/conftest.py
```

## Adding New Test Categories

To add a new test category:

1. Create the test file: `tests/test_newfeature.py`
2. Add necessary imports and test classes
3. Use existing fixtures or create new ones in conftest.py
4. Add appropriate markers
5. Update this README with the new test category

## Performance Testing

For performance-critical code:

```python
import pytest

@pytest.mark.benchmark
def test_performance(benchmark):
    result = benchmark(my_function, large_dataset)
    assert result is not None
```

Run benchmarks:
```bash
pytest tests/ --benchmark-only
```

## Test Maintenance

- **Update fixtures** when data formats change
- **Add tests** for new features immediately
- **Remove obsolete tests** when features are deprecated
- **Keep tests fast** to encourage frequent running
- **Review coverage** regularly to identify gaps

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-cov Documentation](https://pytest-cov.readthedocs.io/)
- [Testing Best Practices](https://docs.python-guide.org/writing/tests/)
