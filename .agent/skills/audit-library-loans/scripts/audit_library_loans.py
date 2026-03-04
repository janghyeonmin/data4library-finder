import os
import csv
import sys
import glob
import unicodedata

def normalize(text):
    return unicodedata.normalize('NFC', text)

def audit_loans(yyyymm):
    # Load library metadata
    metadata_path = "data/build/korean_english_libraries.csv"
    if not os.path.exists(metadata_path):
        print(f"Error: Metadata file not found at {metadata_path}")
        return False
    
    libraries = []
    with open(metadata_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            libraries.append(row)
            
    # Target directory
    target_dir = os.path.join("data", "data4library", "loans", yyyymm)
    if not os.path.exists(target_dir):
        print(f"Error: Data directory for {yyyymm} not found at {target_dir}")
        return False
    
    print(f"Auditing library loan CSVs for {yyyymm} in {target_dir}...")
    
    # Get all CSV files in the directory
    existing_files = glob.glob(os.path.join(target_dir, "*.csv"))
    
    missing_libraries = []
    found_count = 0
    
    for lib in libraries:
        name = normalize(lib['library_name'])
        lib_id = lib['library_id']
        
        # Look for a file that starts with the library name
        found = False
        for file in existing_files:
            if name in normalize(os.path.basename(file)):
                found = True
                break
        
        if found:
            found_count += 1
        else:
            missing_libraries.append(f"{name} ({lib_id})")
            
    if missing_libraries:
        print(f"\nAudit Failed for {yyyymm}:")
        print(f"Found: {found_count}/{len(libraries)}")
        print("Missing Libraries:")
        for missing in missing_libraries:
            print(f"  - {missing}")
        return False
    else:
        print(f"\nAudit Success for {yyyymm}:")
        print(f"All {len(libraries)} library datasets are present.")
        return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 audit_library_loans.py <YYYYMM>")
        sys.exit(1)
    
    yyyymm = sys.argv[1]
    if audit_loans(yyyymm):
        sys.exit(0)
    else:
        sys.exit(1)
