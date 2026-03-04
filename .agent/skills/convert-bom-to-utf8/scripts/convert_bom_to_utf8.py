import sys
import os

def convert_to_utf8(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return False
    
    try:
        # Check for BOM
        with open(file_path, 'rb') as f:
            raw = f.read(3)
            
        if raw == b'\xef\xbb\xbf':
            print(f"Detecting UTF-8 with BOM for {os.path.basename(file_path)}. Converting...")
            
            # Read as utf-8-sig (which handles the BOM)
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                content = f.read()
            
            # Write back as plain utf-8
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            print("Successfully converted to plain UTF-8 (without BOM).")
            return True
        else:
            print(f"No BOM detected in {os.path.basename(file_path)}. File is likely standard UTF-8 or other encoding.")
            return True
            
    except Exception as e:
        print(f"Error during conversion: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 convert_bom_to_utf8.py <file_path>")
        sys.exit(1)
        
    for path in sys.argv[1:]:
        convert_to_utf8(path)
