"""
SSP Data Variable Analysis Script
Generates a formatted report analyzing variables, scenarios, regions, and years
from the extracted SSP extensions data.
"""

import pandas as pd
import numpy as np
from datetime import datetime
import sys

def analyze_ssp_data(input_file="./output/ssp-extensions_all_data.xlsx", output_file="./output/ssp_variable_report.txt"):
    """
    Analyze SSP data and generate a formatted report.
    
    Parameters:
    -----------
    input_file : str
        Path to the input Excel file
    output_file : str
        Path to the output text report
    """
    
    print(f"Reading data from {input_file}...")
    
    try:
        # Read the Excel file
        df = pd.read_excel(input_file)
        print(f"✓ Loaded {len(df)} rows")
        
    except FileNotFoundError:
        print(f"✗ Error: File '{input_file}' not found!")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        sys.exit(1)
    
    # Basic required columns check
    required = ['Model', 'Scenario', 'Region', 'Variable', 'Unit']
    missing = [c for c in required if c not in df.columns]
    if missing:
        print(f"✗ Error: Missing required columns: {missing}")
        print(f"Available columns: {list(df.columns)}")
        sys.exit(1)
    
    # Identify year columns (assume numeric column names)
    year_columns = [col for col in df.columns if str(col).isdigit()]
    year_columns = sorted(year_columns)
    if not year_columns:
        print("✗ No year columns detected. Check column names.")
        sys.exit(1)

    # Full list of regions in the entire dataset
    all_regions = sorted(df['Region'].dropna().unique())
    
    print(f"✓ Found {len(year_columns)} year columns: {year_columns[0]} to {year_columns[-1]}")
    print(f"✓ Found {len(df['Variable'].unique())} unique variables")
    print(f"✓ Found {len(all_regions)} total regions in dataset")
    print("\nGenerating report...\n")
    
    # Open output file
    with open(output_file, 'w', encoding='utf-8') as f:
        # Write header
        f.write("=" * 80 + "\n")
        f.write("SSP EXTENSIONS DATA - VARIABLE ANALYSIS REPORT\n")
        f.write("=" * 80 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Source file: {input_file}\n")
        f.write(f"Total rows: {len(df):,}\n")
        f.write(f"Total variables: {len(df['Variable'].unique())}\n")
        f.write(f"Total regions in dataset: {len(all_regions)}\n")
        f.write("=" * 80 + "\n\n")
        
        # Get all unique variables
        variables = sorted(df['Variable'].unique())
        
        # Analyze each variable
        for idx, variable in enumerate(variables, 1):
            # Filter data for this variable
            var_data = df[df['Variable'] == variable]
            
            # Get scenarios
            scenarios = sorted(var_data['Scenario'].unique())
            
            # Determine regions with data and regions with no data (checked against all_regions)
            regions_with_data = []
            regions_no_data = []
            for region in all_regions:
                region_rows = var_data[var_data['Region'] == region]
                # If region has no rows for this variable => treat as no data
                if region_rows.empty:
                    regions_no_data.append(region)
                    continue
                # Otherwise check if all year values are either NA or zero across all rows for the region
                region_values = region_rows[year_columns]
                if region_values.fillna(0).eq(0).all().all():
                    regions_no_data.append(region)
                else:
                    regions_with_data.append(region)
            
            # Years with data (columns that have at least one non-NA and non-zero value across the variable)
            years_with_data = []
            for year in year_columns:
                if not var_data[year].fillna(0).eq(0).all():
                    years_with_data.append(str(year))
            
            # Get unit
            units = var_data['Unit'].unique()
            unit = units[0] if len(units) == 1 else f"Multiple: {', '.join(units)}"

            # Min/max values (across all numeric year columns, include zeros)
            numeric_values = var_data[year_columns].stack().dropna()
            min_value = numeric_values.min() if not numeric_values.empty else None
            max_value = numeric_values.max() if not numeric_values.empty else None
            
            # Write variable section
            f.write(f"\n{'=' * 80}\n")
            f.write(f"VARIABLE {idx}/{len(variables)}: {variable}\n")
            f.write(f"{'=' * 80}\n\n")
            
            f.write(f"Unit: {unit}\n\n")

            if min_value is not None and max_value is not None:
                f.write(f"Min value: {min_value:,.4g}\n")
                f.write(f"Max value: {max_value:,.4g}\n\n")
            else:
                f.write("Min/Max: No data available\n\n")
            
            # Scenarios section
            f.write(f"SCENARIOS ({len(scenarios)}):\n")
            f.write("-" * 80 + "\n")
            for i, scenario in enumerate(scenarios, 1):
                scenario_count = len(var_data[var_data['Scenario'] == scenario])
                f.write(f"  {i:2d}. {scenario:<50} ({scenario_count:,} rows)\n")
            f.write("\n")
            
            # Regions with data section
            f.write(f"REGIONS WITH DATA ({len(regions_with_data)}):\n")
            f.write("-" * 80 + "\n")
            if regions_with_data:
                for i in range(0, len(regions_with_data), 4):
                    chunk = regions_with_data[i:i+4]
                    f.write("  " + " | ".join(f"{r:<18}" for r in chunk) + "\n")
            else:
                f.write("  None\n")
            f.write("\n")
            
            # Regions with no data section (checked against full region list)
            f.write(f"REGIONS WITH NO DATA (all years = 0 or NA OR region absent) ({len(regions_no_data)}):\n")
            f.write("-" * 80 + "\n")
            if regions_no_data:
                for i in range(0, len(regions_no_data), 4):
                    chunk = regions_no_data[i:i+4]
                    f.write("  " + " | ".join(f"{r:<18}" for r in chunk) + "\n")
            else:
                f.write("  None\n")
            f.write("\n")
            
            # Years section
            f.write(f"YEARS WITH DATA ({len(years_with_data)}):\n")
            f.write("-" * 80 + "\n")
            if years_with_data:
                f.write(f"  Range: {years_with_data[0]} - {years_with_data[-1]}\n")
                f.write(f"  Years: {', '.join(years_with_data)}\n")
            else:
                f.write("  No data available\n")
            f.write("\n")
            
            # Summary statistics
            f.write(f"SUMMARY:\n")
            f.write("-" * 80 + "\n")
            total_datapoints = var_data[year_columns].count().sum()
            possible_datapoints = len(var_data) * len(year_columns)
            coverage = (total_datapoints / possible_datapoints * 100) if possible_datapoints > 0 else 0
            
            f.write(f"  Total data points: {total_datapoints:,} / {possible_datapoints:,} ({coverage:.1f}% coverage)\n")
            f.write(f"  Models: {', '.join(sorted(var_data['Model'].unique()))}\n")
            f.write("\n")
            
            # Progress indicator
            print(f"  [{idx}/{len(variables)}] Processed: {variable}")
    
    print(f"\n✓ Report saved to {output_file}")
    print(f"✓ Analyzed {len(variables)} variables")


def main():
    """Main function to run the analysis."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Analyze SSP extensions data and generate a report')
    parser.add_argument('-i', '--input', 
                        default='./output/ssp-extensions_all_data.xlsx',
                        help='Input Excel file (default: ./output/ssp-extensions_all_data.xlsx)')
    parser.add_argument('-o', '--output',
                        default='./output/ssp_variable_report.txt',
                        help='Output report file (default: ./output/ssp_variable_report.txt)')
    
    args = parser.parse_args()
    
    analyze_ssp_data(args.input, args.output)


if __name__ == "__main__":
    main()
