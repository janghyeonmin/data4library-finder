import os
import json
import re
import pandas as pd
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

GRAMMAR_DIR = os.getenv("GRAMMAR_2022_JSON_OUTPUT_DIR")
WORDS_DIR = os.getenv("WORDS_2022_JSON_OUTPUT_DIR")
ISBN_CSV = os.getenv("CSV_PATH", "data/build/isbn_king_james_bible.csv")
REFINED_DATA_DIR = "data/king_james_refined"
OUTPUT_BASE_DIR = "results/sentences"

# Hierarchy for Syntactic Levels (MAX concept)
LEVEL_HIERARCHY = {
    "ELEMENTARY": 1,
    "MIDDLE": 2,
    "MIDDLE_PLUS": 3,
    "HIGH": 4,
    "HIGH_2": 5,
    "HIGH_3": 6,
    "OVER_HIGH": 7,
    "UNKNOWN": 0
}

SENTENCE_THRESHOLD_HIGH = 0.9
SENTENCE_THRESHOLD_LOW = 0.8

def classify_representative_level(elementary_ratio, middle_ratio, high_ratio, excluded_ratio=0.0):
    """
    Classify a representative level based on cumulative thresholds.
    """
    try:
        # Sum elementary and excluded as per project standards
        elementary_total = float(elementary_ratio) + float(excluded_ratio)
        middle_total = elementary_total + float(middle_ratio)
        high_total = middle_total + float(high_ratio)

        if elementary_total >= SENTENCE_THRESHOLD_HIGH:
            return "ELEMENTARY"
        if middle_total >= SENTENCE_THRESHOLD_HIGH:
            return "MIDDLE_PLUS"
        if high_total >= SENTENCE_THRESHOLD_HIGH:
            return "HIGH_2"
        if high_total >= SENTENCE_THRESHOLD_LOW:
            return "HIGH_3"
        return "OVER_HIGH"
    except (ValueError, TypeError):
        return "UNKNOWN"

def get_sentence_map(text_content):
    """Split text into sentences and return as a list."""
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text_content.strip()) if s.strip()]
    return sentences

def analyze_sentences():
    if not os.path.exists(ISBN_CSV):
        print(f"Error: ISBN CSV not found at {ISBN_CSV}")
        return

    df_isbn = pd.read_csv(ISBN_CSV)
    book_data = {}

    for _, row in df_isbn.iterrows():
        isbn = str(row['isbn'])
        book_id = isbn[8:10]
        
        txt_path = os.path.join(REFINED_DATA_DIR, book_id, f"{isbn}.txt")
        if not os.path.exists(txt_path):
            continue
            
        with open(txt_path, 'r', encoding='utf-8') as f:
            verses = f.readlines()
            
        words_file = os.path.join(WORDS_DIR, f"words_2022_{isbn}.json")
        grammar_file = os.path.join(GRAMMAR_DIR, f"grammar_2022_{isbn}.json")
        
        if not os.path.exists(words_file) or not os.path.exists(grammar_file):
            continue
            
        with open(words_file, 'r', encoding='utf-8') as f:
            words_details = json.load(f).get("level_metrics", {}).get("row_details", [])
        with open(grammar_file, 'r', encoding='utf-8') as f:
            grammar_details = json.load(f).get("level_metrics", {}).get("row_details", [])
            
        current_sentence_idx = 0
        total_sentences_expected = len(words_details)
        
        for v_idx, verse_text in enumerate(verses):
            v_num = v_idx + 1
            sentences = get_sentence_map(verse_text)
            
            for s_idx, s_text in enumerate(sentences):
                if current_sentence_idx >= total_sentences_expected:
                    break
                    
                w_row = words_details[current_sentence_idx]
                g_row = grammar_details[current_sentence_idx] if current_sentence_idx < len(grammar_details) else {}
                
                # Use "OVER_HIGH" consistently
                w_lvl = w_row.get("sentence_level")
                if w_lvl == "ABOVE_HIGH_SCHOOL": w_lvl = "OVER_HIGH"
                g_lvl = g_row.get("sentence_level")
                if g_lvl == "ABOVE_HIGH_SCHOOL": g_lvl = "OVER_HIGH"

                sentence_data = {
                    "isbn": isbn,
                    "book_id": book_id,
                    "verse_number": v_num,
                    "sentence_index": s_idx + 1,
                    "text": s_text,
                    # Word Metrics
                    "total_words": w_row.get("total_words", 0),
                    "word_elementary_ratio": w_row.get("elementary_word_ratio", 0),
                    "word_middle_ratio": w_row.get("middle_word_ratio", 0),
                    "word_high_ratio": w_row.get("high_word_ratio", 0),
                    "word_excluded_ratio": w_row.get("excluded_word_ratio", 0),
                    "word_unclassified_ratio": w_row.get("unclassified_word_ratio", 0),
                    "word_sentence_level": w_lvl,
                    # Grammar Metrics
                    "total_grammar": g_row.get("total_grammar", 0),
                    "grammar_elementary_ratio": g_row.get("elementary_grammar_ratio", 0),
                    "grammar_middle_ratio": g_row.get("middle_grammar_ratio", 0),
                    "grammar_high_ratio": g_row.get("high_grammar_ratio", 0),
                    "grammar_sentence_level": g_lvl
                }
                
                if book_id not in book_data:
                    book_data[book_id] = []
                book_data[book_id].append(sentence_data)
                current_sentence_idx += 1

    # Save by book
    for book_id, rows in book_data.items():
        book_dir = os.path.join(OUTPUT_BASE_DIR, book_id)
        os.makedirs(book_dir, exist_ok=True)
        
        df_book = pd.DataFrame(rows)
        
        # --- Advanced Verse Aggregation ---
        verse_records = []
        for (isbn, v_num), v_df in df_book.groupby(['isbn', 'verse_number']):
            total_v_words = v_df['total_words'].sum()
            total_v_grammar = v_df['total_grammar'].sum()
            
            # Words: Raw count summation
            rem_words = (v_df['word_elementary_ratio'] * v_df['total_words']).sum()
            mid_words = (v_df['word_middle_ratio'] * v_df['total_words']).sum()
            hi_words = (v_df['word_high_ratio'] * v_df['total_words']).sum()
            ex_words = (v_df['word_excluded_ratio'] * v_df['total_words']).sum()
            
            v_word_elem_ratio = rem_words / total_v_words if total_v_words > 0 else 0
            v_word_mid_ratio = mid_words / total_v_words if total_v_words > 0 else 0
            v_word_hi_ratio = hi_words / total_v_words if total_v_words > 0 else 0
            
            v_word_level = classify_representative_level(v_word_elem_ratio, v_word_mid_ratio, v_word_hi_ratio, ex_words/total_v_words if total_v_words > 0 else 0)

            # Grammar: Raw count summation
            rem_gram = (v_df['grammar_elementary_ratio'] * v_df['total_grammar']).sum()
            mid_gram = (v_df['grammar_middle_ratio'] * v_df['total_grammar']).sum()
            hi_gram = (v_df['grammar_high_ratio'] * v_df['total_grammar']).sum()
            
            v_gram_elem_ratio = rem_gram / total_v_grammar if total_v_grammar > 0 else 0
            v_gram_mid_ratio = mid_gram / total_v_grammar if total_v_grammar > 0 else 0
            v_gram_hi_ratio = hi_gram / total_v_grammar if total_v_grammar > 0 else 0

            # Syntactic Level: MAX Concept
            v_levels = [LEVEL_HIERARCHY.get(lvl, 0) for lvl in v_df['grammar_sentence_level'].dropna()]
            max_lvl_val = max(v_levels) if v_levels else 0
            # Retrieve label for max value
            v_gram_level = next((k for k, v in LEVEL_HIERARCHY.items() if v == max_lvl_val), "UNKNOWN")
            
            verse_records.append({
                "isbn": isbn,
                "verse_number": v_num,
                "verse_total_words": total_v_words,
                "verse_total_grammar": total_v_grammar,
                "verse_average_word_elementary_ratio": v_word_elem_ratio,
                "verse_average_grammar_elementary_ratio": v_gram_elem_ratio,
                "verse_mode_word_level": v_word_level,
                "verse_mode_grammar_level": v_gram_level
            })
            
        verse_agg = pd.DataFrame(verse_records)
        
        # Save results
        df_book.to_csv(os.path.join(book_dir, f"king_james_bible_sentence_analysis_{book_id}.csv"), index=False)
        df_book.to_json(os.path.join(book_dir, f"king_james_bible_sentence_analysis_{book_id}.json"), orient="records", force_ascii=False, indent=4)
        verse_agg.to_csv(os.path.join(book_dir, f"king_james_bible_verse_analysis_{book_id}.csv"), index=False)
        verse_agg.to_json(os.path.join(book_dir, f"king_james_bible_verse_analysis_{book_id}.json"), orient="records", force_ascii=False, indent=4)
        
    print(f"Analysis complete. Results stored in {OUTPUT_BASE_DIR}")

if __name__ == "__main__":
    analyze_sentences()
