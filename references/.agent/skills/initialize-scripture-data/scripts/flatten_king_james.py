import os
import shutil
import csv

source_dir = '/Users/janghyeonmin/Coding/Antigravity/BIBLES/ocr_king_james_bible/data/king_james_refined'
target_dir = '/Users/janghyeonmin/Coding/Antigravity/BIBLES/ocr_king_james_bible/results/king_james_bible'
build_dir = '/Users/janghyeonmin/Coding/Antigravity/BIBLES/ocr_king_james_bible/data/build'
csv_path = os.path.join(build_dir, 'isbn_king_james_bible.csv')

def flatten_and_generate_csv():
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    if not os.path.exists(build_dir):
        os.makedirs(build_dir)
    
    isbn_data = []
    
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.txt'):
                isbn = os.path.splitext(file)[0]
                # Assuming the file name is the 13-digit ISBN
                if isbn.isdigit() and len(isbn) == 13:
                    source_path = os.path.join(root, file)
                    dest_path = os.path.join(target_dir, file)
                    
                    # Copy and flatten
                    shutil.copy2(source_path, dest_path)
                    
                    # Add to CSV list
                    # Header: isbn, path
                    # path format: king_james_bible/{isbn}.txt
                    isbn_data.append({'isbn': isbn, 'path': f'king_james_bible/{file}'})
    
    # Sort by ISBN for consistency
    isbn_data.sort(key=lambda x: x['isbn'])
    
    with open(csv_path, mode='w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['isbn', 'path'])
        writer.writeheader()
        writer.writerows(isbn_data)
        
    print(f"Flattened {len(isbn_data)} files to {target_dir}")
    print(f"Generated CSV at {csv_path}")

if __name__ == "__main__":
    flatten_and_generate_csv()
