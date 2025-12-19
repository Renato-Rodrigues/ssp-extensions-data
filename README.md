# SSP Extensions Data Extractor

A Python script to extract and process Shared Socioeconomic Pathways (SSP) data from the ixmp4 platform, with automated filtering and Excel export capabilities.

## Features

- **Bulk Data Extraction**: Downloads all available runs from the `ssp-extensions` platform
- **Automated Filtering**: Removes regional aggregations, keeping only country level data:
  - Regions with pattern `(R#)` or `(R##)` (e.g., "World (R5)", "Asia (R11)")
  - Regions containing "AIM/CGE"
- **Multi-Model Support**: Processes data from multiple models and scenarios simultaneously
- **Excel Export**: Saves filtered data in IAMC-compatible Excel format
- **Progress Tracking**: Real-time console output showing processing status

## Requirements

- Python 3.8 or higher
- Required packages:
  - `pyam-iamc` (climate scenario data handling)
  - `ixmp4` (data platform interface)
  - `pandas` (data manipulation)
  - `openpyxl` (Excel file support)

## Installation

### Step 1: Install Python
Ensure you have Python 3.8+ installed. Check your version:
```bash
python --version
```

### Step 2: Install Required Packages

#### Option A: Install all at once (Recommended)
```bash
pip install pyam-iamc ixmp4 pandas openpyxl
```

#### Option B: Install from requirements file
Create a `requirements.txt` file:
```
pyam-iamc>=2.0.0
ixmp4>=0.9.0
pandas>=1.5.0
openpyxl>=3.0.0
```

Then install:
```bash
pip install -r requirements.txt
```

### Important Note about pyam
⚠️ **Make sure to install `pyam-iamc`, NOT `pyam`**

There are two different packages with similar names:
- `pyam` - A different package for assortative matching problems (WRONG)
- `pyam-iamc` - The correct package for climate scenario data (CORRECT)

If you accidentally installed the wrong one:
```bash
pip uninstall pyam
pip install pyam-iamc
```

## Troubleshooting Installation

### Pydantic Version Conflicts
If you encounter errors related to `pydantic` and `ixmp4`:

```bash
# Try upgrading ixmp4
pip install --upgrade ixmp4

# Or install compatible versions
pip install "pydantic>=2.0,<3.0"
```

### Import Errors
If you get `ImportError` or `AttributeError`:

```bash
# Clean reinstall
pip uninstall pyam pyam-iamc ixmp4
pip cache purge
pip install pyam-iamc ixmp4
```

## How to Run

1. **Place the script** in your working directory (e.g., `extract_ssp_data.py`)

2. **Run the script**:
   ```bash
   python extract_ssp_data.py
   ```

3. **Monitor progress**: The script will display:
   - Total number of runs found
   - List of all available models and scenarios
   - Processing status for each run
   - Filtering statistics

4. **Output**: The script generates `./output/ssp-extensions_all_data.xlsx` containing:
   - All scenarios from the platform
   - Filtered data (unwanted regions removed)
   - IAMC-compatible format with columns: model, scenario, region, variable, unit, and year columns

## Script Configuration

### Adjust Region Filters
To modify which regions are removed, edit the filtering logic:
```python
# Current filters: (R##) pattern and "AIM/CGE"
regions_to_remove = [r for r in all_regions 
                     if re.search(r'\(R\d{1,2}\)', r) or 'AIM/CGE' in r]
```

Add more filters by extending the condition:
```python
# Example: Also remove regions containing "OECD"
regions_to_remove = [r for r in all_regions 
                     if re.search(r'\(R\d{1,2}\)', r) 
                     or 'AIM/CGE' in r 
                     or 'OECD' in r]
```

### Change Output Filename
```python
output_file = "your_custom_filename.xlsx"
```

## Understanding the Output

The Excel file contains IAMC-formatted data with these columns:
- **model**: Model name (e.g., "Governance Model (2020)")
- **scenario**: Scenario name (e.g., "SSP2")
- **region**: Geographic region (filtered)
- **variable**: Variable name (e.g., "GDP|PPP")
- **unit**: Unit of measurement
- **Year columns**: 2005, 2010, 2015, etc.

## Expected Output Example

```
Total runs found: 15

Available runs:
  - Model: Governance Model (2020), Scenario: SSP1, Version: 1
  - Model: Governance Model (2020), Scenario: SSP2, Version: 1
  ...

Processing run 1/15: Governance Model (2020) - SSP1
  ✓ Got 1250 rows

...

Total rows before filtering: 18750
Original regions: 45
Removed regions (12): ['World (R5)', 'Asia (R11)', 'AIM/CGE Region 1', ...]
Kept regions: 33
Total rows after filtering: 13860

✓ Saved to ssp-extensions_all_data.xlsx
```

## Common Issues

### "Platform not found" error
Make sure the platform name is correct and you have access to it.

### "No data found" error
The platform may be empty or you may not have permissions to access the data.

### Excel file too large
If the output file is too large, consider:
- Filtering specific scenarios before processing
- Using CSV format instead: `df_filtered.to_csv("output.csv")`
- Processing data in batches

### Memory errors
For very large datasets:
- Process runs individually instead of combining all at once
- Use data sampling or chunking
- Increase available system memory

## Additional Resources

- [pyam documentation](https://pyam-iamc.readthedocs.io/)
- [ixmp4 documentation](https://docs.ece.iiasa.ac.at/projects/ixmp4/)
- [IAMC data format](https://pyam-iamc.readthedocs.io/en/stable/data.html)
- [SSP extensions database](https://ssp-extensions.apps.ece.iiasa.ac.at/)

## License

This script is provided as-is for research and educational purposes.

