
## Data Analysis Tool

### analyze_ssp_data.py

This companion script generates a comprehensive formatted report analyzing the extracted SSP data.

#### Features

- **Variable-by-Variable Analysis**: Detailed breakdown of each variable in the dataset
- **Scenario Listing**: Shows all scenarios containing each variable with row counts
- **Regional Coverage**: Lists regions that have actual data values (not just NaN)
- **Temporal Coverage**: Identifies which years contain data for each variable
- **Summary Statistics**: Data coverage percentages and model information
- **Formatted Output**: Clean, readable text report with organized sections

#### How to Use

**Basic usage** (uses default filenames):
```bash
python analyze_ssp_data.py
```

**Specify custom input/output files**:
```bash
python analyze_ssp_data.py -i your_data.xlsx -o your_report.txt
```

**Command-line options**:
```bash
python analyze_ssp_data.py --help
```

Options:
- `-i`, `--input`: Input Excel file (default: `ssp-extensions_all_data.xlsx`)
- `-o`, `--output`: Output report file (default: `ssp_variable_report.txt`)

#### Example Output

The generated report includes sections like this for each variable:

```
================================================================================
VARIABLE 1/125: GDP|PPP
================================================================================

Unit: billion US$2005/yr

SCENARIOS (5):
--------------------------------------------------------------------------------
   1. SSP1                                                (450 rows)
   2. SSP2                                                (450 rows)
   3. SSP3                                                (450 rows)
   4. SSP4                                                (450 rows)
   5. SSP5                                                (450 rows)

REGIONS WITH DATA (15):
--------------------------------------------------------------------------------
  Asia              | Europe            | North America     | World             

YEARS WITH DATA (18):
--------------------------------------------------------------------------------
  Range: 2005 - 2100
  Years: 2005, 2010, 2015, 2020, 2025, 2030, 2035, 2040, 2045, 2050...

SUMMARY:
--------------------------------------------------------------------------------
  Total data points: 8,100 / 9,000 (90.0% coverage)
  Models: Governance Model (2020)
```

#### Workflow

1. Run the data extraction script: `python extract_ssp_data.py`
2. This creates `ssp-extensions_all_data.xlsx`
3. Run the analysis script: `python analyze_ssp_data.py`
4. Review the generated `ssp_variable_report.txt`
