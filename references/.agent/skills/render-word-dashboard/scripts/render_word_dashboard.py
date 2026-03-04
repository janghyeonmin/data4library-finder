import json
import os
import sys
from datetime import datetime
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

def generate_dashboard():
    print("🚀 Starting Refined Word Dashboard Generation...")
    
    # Paths
    SCRIPT_PATH = Path(__file__).resolve()
    PROJECT_ROOT = SCRIPT_PATH.parent.parent.parent.parent.parent
    
    data_path = PROJECT_ROOT / "results/words/king_james_bible_word_data.json"
    chapters_path = PROJECT_ROOT / "results/chapters/king_james_bible_chapter_analysis_2022.json"
    raw_chapters_path = PROJECT_ROOT / "data/raw/raw_chapters.json"
    template_dir = PROJECT_ROOT / ".agent/skills/render-word-dashboard/resources/templates"
    output_path = PROJECT_ROOT / "results/words/king_james_bible_word_analysis.html"
    
    # 1. Load Data
    if not os.path.exists(data_path):
        print(f"❌ Error: Word data not found at {data_path}")
        return

    with open(data_path, 'r', encoding='utf-8') as f:
        word_data = json.load(f)
        
    book_map = {}
    if os.path.exists(chapters_path):
        with open(chapters_path, 'r', encoding='utf-8') as f:
            chapters_data = json.load(f)
            for entry in chapters_data:
                bid = entry.get("book_id")
                bname = entry.get("book_name")
                if bid and bname and bid not in book_map:
                    book_map[bid] = f"[{bid}] {bname}"
    
    # 1.1 Load and Build Verse Text Map
    verse_text_map = {}
    if os.path.exists(raw_chapters_path):
        print("📖 Building Verse Text Map...")
        with open(raw_chapters_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
            for book in raw_data:
                seq = book.get("sequence")
                if not seq: continue
                bid = f"{seq:02d}"
                for verse_str in book.get("verses", []):
                    try:
                        loc, text = verse_str.split(' ', 1)
                        ch, vs = loc.split(':')
                        # Zero-pad ch and vs to 3 digits to match ledger format (e.g. 01-001-001)
                        key = f"{bid}-{int(ch):03d}-{int(vs):03d}"
                        verse_text_map[key] = text
                    except:
                        continue
    
    # 2. Define Groups (Fixed Order)
    groups = ["ELEMENTARY", "MIDDLE", "HIGH", "EXCLUDED", "UNCLASSIFIED"]

    # 3. Prepare Data for Template
    sorted_words = [{
        "w": k, 
        "l": v["group"].upper(), 
        "f": v["frequency"], 
        "o": v["occurrences"],
        "bc": len(set(loc.split('-')[0] for loc in v["occurrences"]))
    } for k, v in word_data.items()]
    
    # 4. Render Template
    print(f"🎨 Rendering dashboard using template from: {template_dir}")
    env = Environment(loader=FileSystemLoader(str(template_dir)))
    template = env.get_template('dashboard_template.html')
    
    html_content = template.render(
        groups=groups,
        groups_json=json.dumps(groups),
        book_map_items=sorted(book_map.items()),
        book_map_json=json.dumps(book_map),
        words_json=json.dumps(sorted_words),
        verse_text_map_json=json.dumps(verse_text_map),
        generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    
    # Ensure output directory exists
    os.makedirs(output_path.parent, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Refined Word Dashboard generated successfully at: {output_path}")

if __name__ == "__main__":
    generate_dashboard()
