import os
import csv
import sys
import re
import unicodedata

def normalize(text):
    return unicodedata.normalize('NFC', text)

COLUMN_MAPPING = {
    "번호": "number",
    "ISBN": "isbn",
    "세트 ISBN": "set_isbn",
    "도서명": "title",
    "저자": "author",
    "출판사": "publisher",
    "발행년도": "publication_year",
    "부가기호": "addition_code",
    "권": "volume",
    "주제분류번호": "classification_number",
    "도서권수": "book_count",
    "대출건수": "loan_count",
    "등록일자": "registration_date"
}

class LanguageFilter:
    @staticmethod
    def is_likely_korean_book(title, isbn):
        # Rule 1: ISBN starts with 979 or 9788 (Korea)
        str_isbn = str(isbn)
        is_korean_isbn = str_isbn.startswith('979') or str_isbn.startswith('9788')
        
        # Rule 2: Title contains Korean characters
        contains_korean = bool(re.search('[가-힣]', str(title)))
        
        # If it has a Korean ISBN AND Korean in the title, filter it out
        if is_korean_isbn and contains_korean:
            return True
        return False

def transform_csv(input_path, output_dir, library_id, yyyymm):
    if not os.path.exists(input_path):
        print(f"Error: Input file not found at {input_path}")
        return False
    
    os.makedirs(output_dir, exist_ok=True)
    filename = f"data4library_loans_{library_id}_{yyyymm}.csv"
    output_path = os.path.join(output_dir, filename)
    
    stats = {"total": 0, "kept": 0, "filtered": 0}
    
    # Attempt to detect encoding
    content = None
    applied_encoding = None
    
    try:
        with open(input_path, 'rb') as f:
            raw_data = f.read()
            
        # Check for UTF-8 BOM
        if raw_data.startswith(b'\xef\xbb\xbf'):
            raw_data = raw_data[3:]
            
        for enc in ['utf-8', 'cp949']:
            try:
                content = raw_data.decode(enc)
                applied_encoding = enc
                break
            except UnicodeDecodeError:
                continue
    except Exception as e:
        print(f"Error reading {input_path}: {e}")
        return False
            
    if not content:
        print(f"Error: Could not decode {input_path} (BOM stripped if present) with UTF-8 or CP949.")
        return False

    try:
        # Split lines and use csv reader on strings
        reader = csv.DictReader(content.splitlines())
        
        # Prepare output fields based on requested order (COLUMN_MAPPING values)
        header_keys = reader.fieldnames
        if not header_keys:
            print(f"Error: No headers found in {input_path}")
            return False
            
        out_fields = []
        valid_mappings = {}
        # Iterate through COLUMN_MAPPING to maintain consistent ordering
        for k, v in COLUMN_MAPPING.items():
            if k in header_keys:
                out_fields.append(v)
                valid_mappings[k] = v
        
        with open(output_path, 'w', encoding='utf-8', newline='') as fout:
            writer = csv.DictWriter(fout, fieldnames=out_fields)
            writer.writeheader()
            
            for row in reader:
                stats["total"] += 1
                title = row.get("도서명", "")
                isbn = row.get("ISBN", "")
                
                if LanguageFilter.is_likely_korean_book(title, isbn):
                    stats["filtered"] += 1
                    continue
                
                # Create transformed row
                new_row = {}
                for k, v in valid_mappings.items():
                    new_row[v] = row.get(k, "")
                
                writer.writerow(new_row)
                stats["kept"] += 1
                    
        print(f"Processed: {os.path.basename(input_path)} (Encoding: {applied_encoding})")
        print(f"  - Output: {output_path}")
        print(f"  - Records: Total={stats['total']}, Kept={stats['kept']}, Filtered={stats['filtered']}")
        return True
                    
        print(f"Processed: {os.path.basename(input_path)}")
        print(f"  - Output: {output_path}")
        print(f"  - Records: Total={stats['total']}, Kept={stats['kept']}, Filtered={stats['filtered']}")
        return True
        
    except Exception as e:
        print(f"Error transforming file {input_path}: {e}")
        return False

def get_library_mapping():
    metadata_path = "data/build/korean_english_libraries.csv"
    mapping = {}
    if os.path.exists(metadata_path):
        with open(metadata_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                mapping[row['library_name']] = row['library_id']
    return mapping

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 transform_loan_data.py <YYYYMM>")
        sys.exit(1)
        
    yyyymm = sys.argv[1]
    input_root = os.path.join("data", "data4library", "loans", yyyymm)
    output_root = os.path.join("results", "build", "data4library", "loans", yyyymm)
    
    if not os.path.exists(input_root):
        print(f"Error: Directory {input_root} not found.")
        sys.exit(1)
        
    lib_mapping = get_library_mapping()
    
    files = [f for f in os.listdir(input_root) if f.endswith(".csv")]
    success_count = 0
    
    for file in files:
        # Match library name from filename
        lib_id = None
        norm_file = normalize(file)
        for name, mid in lib_mapping.items():
            if normalize(name) in norm_file:
                lib_id = mid
                break
        
        if not lib_id:
            print(f"Warning: Could not identify library ID for file {file}. Skipping.")
            continue
            
        if transform_csv(os.path.join(input_root, file), output_root, lib_id, yyyymm):
            success_count += 1
            
    print(f"\nTransformation Complete for {yyyymm}: {success_count} files processed.")
