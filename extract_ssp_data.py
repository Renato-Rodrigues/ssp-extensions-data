from pyam import IamDataFrame
import ixmp4
import pandas as pd
import re
import os

platform = ixmp4.Platform("ssp-extensions")

# Get all runs
print("\nAcquiring available runs...")
all_runs = platform.runs.list()

print(f"\nTotal runs found: {len(all_runs)}")
print("\nAvailable runs:")
for run in all_runs:
    print(f"  - Model: {run.model.name}, Scenario: {run.scenario.name}, Version: {run.version}")

# Collect data from all runs
all_data = []

print("\nCollecting data from all runs...")
for i, run in enumerate(all_runs):
    print(f"\nProcessing run {i+1}/{len(all_runs)}: {run.model.name} - {run.scenario.name}")
    
    try:
        # Get the IAMC data
        iamc_data = run.iamc.tabulate()
        
        # Add model and scenario columns if they're missing
        if 'model' not in iamc_data.columns:
            iamc_data['model'] = run.model.name
        if 'scenario' not in iamc_data.columns:
            iamc_data['scenario'] = run.scenario.name
        
        all_data.append(iamc_data)
        print(f"  ✓ Got {len(iamc_data)} rows")
        
    except Exception as e:
        print(f"  ✗ Error: {e}")

# Combine all data
if all_data:
    combined_data = pd.concat(all_data, ignore_index=True)
    print(f"\nTotal rows before filtering: {len(combined_data)}")
    
    # Create IamDataFrame
    df = IamDataFrame(combined_data)
    
    # Filter out regions with pattern (R#) or (R##)
    all_regions = df.region
    regions_to_remove = [r for r in all_regions if re.search(r'\(R\d{1,2}\)', r) or 'AIM/CGE' in r or 'World' in r]
    regions_to_keep = [r for r in all_regions if not (re.search(r'\(R\d{1,2}\)', r) or 'AIM/CGE' in r or 'World' in r)]
    
    df_filtered = df.filter(region=regions_to_keep)
    
    print(f"\nOriginal regions: {len(all_regions)}")
    print(f"Removed regions ({len(regions_to_remove)}): {regions_to_remove}")
    print(f"Kept regions: {len(regions_to_keep)}")
    print(f"\nTotal rows after filtering: {len(df_filtered.data)}")
    
    print("\nFiltered data preview:")
    print(df_filtered.head())
    
    # Save to Excel
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "ssp-extensions_all_data.xlsx")
    df_filtered.to_excel(output_file)
    print(f"\n✓ Saved to {output_file}")
else:
    print("\nNo data found!")