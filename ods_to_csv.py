import pandas as pd
import sys
import os

def ods_to_csv(ods_path, csv_path, sheet_name=0):
    """
    Convert an ODS file to CSV.
    
    :param ods_path: Path to the input ODS file
    :param csv_path: Path to save the output CSV file
    :param sheet_name: Sheet index or name (default: first sheet)
    """
    try:
        # Validate file existence
        if not os.path.isfile(ods_path):
            raise FileNotFoundError(f"ODS file not found: {ods_path}")
        
        # Read ODS file
        df = pd.read_excel(ods_path, engine="odf", sheet_name=sheet_name)
        
        # Save as CSV
        df.to_csv(csv_path, index=False)
        print(f"✅ Successfully converted '{ods_path}' to '{csv_path}'")
    
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    # Example usage
    if len(sys.argv) != 3:
        print("Usage: python ods_to_csv.py input.ods output.csv")
    else:
        ods_to_csv(sys.argv[1], sys.argv[2])

