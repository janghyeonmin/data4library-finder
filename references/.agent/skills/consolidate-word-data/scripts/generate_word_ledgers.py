import os
import json
import csv
import re
from pathlib import Path
from collections import defaultdict
from dotenv import load_dotenv

def generate_word_data():
    load_dotenv()
    
    # Paths
    base_dir = Path("/Users/janghyeonmin/Coding/Antigravity/BIBLES/ocr_king_james_bible")
    isbn_csv_path = base_dir / "data/build/isbn_king_james_bible.csv"
    text_dir = base_dir / "results/king_james_bible"
    words_json_dir = Path(os.getenv("WORDS_2022_JSON_OUTPUT_DIR", "/Volumes/OCR/2022/words/json"))
    output_dir = base_dir / "results/words"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"🚀 Starting Word Data Generation...")
    
    # 1. Load ISBN Mapping (ISBN -> {book_id, chapter, verse_start})
    isbn_map = {}
    if not isbn_csv_path.exists():
        print(f"❌ Error: ISBN CSV not found at {isbn_csv_path}")
        return

    with open(isbn_csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            isbn = row['isbn'].strip()
            isbn_map[isbn] = {
                "book_id": row['isbn'][8:10], # Book ID (01-66)
                "chapter": int(row['isbn'][10:13]), # Chapter ID
                "verse_start": 1
            }

    # 2. Build Word -> Category mapping from all words_2022_*.json files
    category_names = {
        "1": "Elementary",
        "2": "Middle",
        "3": "High",
        "4": "Excluded",
        "5": "Unclassified",
        "6": "Non-English"
    }
    
    word_to_category = {}
    print(f"   Building Word-Category mapping from {words_json_dir}...")
    
    for isbn in isbn_map.keys():
        json_path = words_json_dir / f"words_2022_{isbn}.json"
        if json_path.exists():
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                matrix = data.get("matrix_metrics", {})
                for cat_id, details in matrix.items():
                    cat_name = category_names.get(cat_id, "Unknown")
                    for w in details.get("word", []):
                        word_to_category[w.lower()] = cat_name

    # 3. Process each book's text and aggregate
    word_data = defaultdict(lambda: {"group": "Unknown", "frequency": 0, "occurrences": set()})
    word_by_book = defaultdict(lambda: defaultdict(set))
    word_by_group = defaultdict(set)
    
    print(f"   Analyzing text files in {text_dir}...")
    
    text_files = sorted(list(text_dir.glob("*.txt")))
    for t_file in text_files:
        isbn = t_file.stem
        if isbn not in isbn_map:
            continue
            
        meta = isbn_map[isbn]
        book_id = meta["book_id"]
        chapter = meta["chapter"]
        verse_start = meta["verse_start"]
        
        with open(t_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        for i, line in enumerate(lines):
            verse_num = verse_start + i
            location_code = f"{book_id}-{chapter:03d}-{verse_num:03d}"
            
            tokens = re.findall(r"\b\w+\b", line.lower())
            for t in tokens:
                cat = word_to_category.get(t, "Unclassified")
                
                entry = word_data[t]
                entry["group"] = cat
                entry["frequency"] += 1
                entry["occurrences"].add(location_code)
                
                word_by_book[book_id][cat].add(t)
                word_by_group[cat].add(t)

    print(f"   Finalizing and sorting data...")

    final_word_data = {}
    for word in sorted(word_data.keys()):
        data = word_data[word]
        final_word_data[word] = {
            "group": data["group"],
            "frequency": data["frequency"],
            "occurrences": sorted(list(data["occurrences"]))
        }
        
    final_word_by_book = {}
    for b_id in sorted(word_by_book.keys()):
        final_word_by_book[b_id] = {}
        for cat in sorted(word_by_book[b_id].keys()):
            final_word_by_book[b_id][cat] = sorted(list(word_by_book[b_id][cat]))
            
    final_word_by_group = {}
    for cat in sorted(word_by_group.keys()):
        final_word_by_group[cat] = sorted(list(word_by_group[cat]))

    # Save results
    print(f"   Saving results to {output_dir}...")
    
    with open(output_dir / "king_james_bible_word_data.json", 'w', encoding='utf-8') as f:
        json.dump(final_word_data, f, indent=4, ensure_ascii=False)
        
    with open(output_dir / "king_james_bible_word_by_book.json", 'w', encoding='utf-8') as f:
        json.dump(final_word_by_book, f, indent=4, ensure_ascii=False)
        
    with open(output_dir / "king_james_bible_word_by_group.json", 'w', encoding='utf-8') as f:
        json.dump(final_word_by_group, f, indent=4, ensure_ascii=False)

    print(f"✅ Word Data generated successfully!")

if __name__ == "__main__":
    generate_word_data()
