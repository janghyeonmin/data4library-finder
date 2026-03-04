import json
import os
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
import jinja2

def generate_dashboard():
    # Setup paths
    load_dotenv()
    base_dir = Path("/Users/janghyeonmin/Coding/Antigravity/BIBLES/ocr_king_james_bible")
    
    # Input paths
    chapters_json_path = base_dir / "results/chapters/king_james_bible_chapter_analysis_2022.json"
    sentences_dir = base_dir / "results/sentences"
    template_path = base_dir / ".agent/skills/render-sentence-dashboard/resources/templates/dashboard_template.html"
    
    # Output path
    output_html_path = base_dir / "results/sentences/king_james_bible_sentence_analysis.html"
    
    # Ensure output directory exists
    output_html_path.parent.mkdir(parents=True, exist_ok=True)

    # Load chapter data for book metadata
    if not chapters_json_path.exists():
        print(f"Error: {chapters_json_path} not found.")
        return

    with open(chapters_json_path, 'r', encoding='utf-8') as f:
        chapters_data = json.load(f)

    # Extract unique books and their metadata
    books = {}
    total_stats = {
        "book_count": 0,
        "total_verses": 0,
        "total_sentences": 0,
        "total_words": 0
    }

    # Prepare embedding data
    all_sentences_data = {}
    all_verses_stats = {}

    print("Embedding data for 66 books... This may take a moment.")
    for chapter in chapters_data:
        book_id = chapter['book_id']
        if book_id not in books:
            books[book_id] = {
                "id": book_id,
                "name": chapter['book_name'],
                "testament": chapter['testament'],
                "chapter_count": 0,
                "verse_count": 0,
                "sentence_count": 0,
                "word_count": 0
            }
            
            # Load partitioned data for this book
            book_sent_path = sentences_dir / book_id / f"king_james_bible_sentence_analysis_{book_id}.json"
            book_stats_path = sentences_dir / book_id / f"king_james_bible_verse_analysis_{book_id}.json"
            
            if book_sent_path.exists():
                with open(book_sent_path, 'r', encoding='utf-8') as f:
                    all_sentences_data[book_id] = json.load(f)
            if book_stats_path.exists():
                with open(book_stats_path, 'r', encoding='utf-8') as f:
                    all_verses_stats[book_id] = json.load(f)
        
        books[book_id]["chapter_count"] += 1
        books[book_id]["verse_count"] += chapter.get('verse_count', 0)
        books[book_id]["sentence_count"] += chapter.get('sentence_count', 0)
        books[book_id]["word_count"] += chapter.get('word_count', 0)
        
        total_stats["total_verses"] += chapter.get('verse_count', 0)
        total_stats["total_sentences"] += chapter.get('sentence_count', 0)
        total_stats["total_words"] += chapter.get('word_count', 0)

    total_stats["book_count"] = len(books)
    # Format large numbers for display in template cards
    display_stats = {
        "book_count": str(total_stats["book_count"]),
        "total_verses": f"{total_stats['total_verses']:,}",
        "total_sentences": f"{total_stats['total_sentences']:,}",
        "total_words": f"{total_stats['total_words']:,}"
    }
    
    sorted_books = sorted(books.values(), key=lambda x: x['id'])
    generation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Load and render template
    if not template_path.exists():
        print(f"Error: Template not found at {template_path}")
        return

    with open(template_path, 'r', encoding='utf-8') as f:
        template_content = f.read()

    template = jinja2.Template(template_content)
    
    html_output = template.render(
        total_stats=display_stats,
        generation_date=generation_date,
        books_json=json.dumps(sorted_books),
        sentences_data_json=json.dumps(all_sentences_data),
        verses_stats_json=json.dumps(all_verses_stats)
    )
    
    with open(output_html_path, 'w', encoding='utf-8') as f:
        f.write(html_output)
    
    print(f"✅ Dashboard generated successfully at: {output_html_path}")

if __name__ == "__main__":
    generate_dashboard()
