import csv
import sys
import os

def validate_csv(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return False

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)
            expected_cols = len(header)
            
            row_count = 1
            errors = []
            for row in reader:
                row_count += 1
                if len(row) != expected_cols:
                    errors.append(f"Line {row_count}: Expected {expected_cols} columns, but got {len(row)}. Content: {row}")
                
            if not errors:
                print(f"Success: CSV integrity verified for {os.path.basename(file_path)}.")
                print(f"Total rows: {row_count}")
                return True
            else:
                print(f"Failure: Found {len(errors)} structural errors in {os.path.basename(file_path)}.")
                for error in errors[:10]:
                    print(error)
                if len(errors) > 10:
                    print(f"... and {len(errors) - 10} more errors.")
                return False

    except UnicodeDecodeError as e:
        print(f"Encoding Error: {file_path} is not encoded in UTF-8. {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 validate_csv.py <path_to_csv>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    if validate_csv(file_path):
        sys.exit(0)
    else:
        sys.exit(1)
