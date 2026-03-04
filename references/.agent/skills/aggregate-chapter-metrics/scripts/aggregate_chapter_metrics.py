import json
import os
import pandas as pd
from dotenv import load_dotenv

def load_environment():
    load_dotenv()
    grammar_dir = os.getenv("GRAMMAR_2022_JSON_OUTPUT_DIR")
    words_dir = os.getenv("WORDS_2022_JSON_OUTPUT_DIR")
    return grammar_dir, words_dir



def aggregate_data(stats_path):
    grammar_dir, words_dir = load_environment()
    
    with open(stats_path, 'r', encoding='utf-8') as f:
        stats_data = json.load(f)
        
    all_rows = []
    
    for ch in stats_data.get('chapter_details', []):
        isbn = ch.get('id')
        if not isbn:
            continue
            
        # Base data from linguistic_stats.json
        row = {
            "id": isbn,
            "testament": "Old Testament" if ch.get("is_old_testament") else "New Testament",
            "book_name": ch.get("book"),       # User updated JSON to include full book name
            "book_id": ch.get("book_id"),
            "chapter_number": ch.get("chapter_number"),
            "verse_count": ch.get("verses"),
            "sentence_count": ch.get("sentences"),
            "word_count": ch.get("words"),
            "unique_word_count": ch.get("unique_words"),
            "avg_sentence_length": ch.get("words_per_sentence"),
            "avg_verse_length": round(ch.get("words") / ch.get("verses"), 2) if ch.get("verses") > 0 else 0
        }
        
        # Load Grammar Data
        grammar_file = os.path.join(grammar_dir, f"grammar_2022_{isbn}.json")
        if os.path.exists(grammar_file):
            with open(grammar_file, 'r', encoding='utf-8') as gf:
                g_metrics = json.load(gf).get("level_metrics", {})
                row["grammar_elementary_ratio"] = g_metrics.get("elementary_grammar_ratio", 0)
                row["grammar_middle_ratio"] = g_metrics.get("middle_grammar_ratio", 0)
                row["grammar_high_ratio"] = g_metrics.get("high_grammar_ratio", 0)
                row["grammar_sentence_elementary_ratio"] = g_metrics.get("elementary_sentence_ratio", 0)
                row["grammar_sentence_middle_ratio"] = g_metrics.get("middle_sentence_ratio", 0)
                row["grammar_sentence_high_ratio"] = g_metrics.get("high_sentence_ratio", 0)
        else:
            print(f"Warning: Grammar file missing for ISBN {isbn}")
            
        # Load Words Data
        words_file = os.path.join(words_dir, f"words_2022_{isbn}.json")
        if os.path.exists(words_file):
            with open(words_file, 'r', encoding='utf-8') as wf:
                w_metrics = json.load(wf).get("level_metrics", {})
                row["word_elementary_ratio"] = w_metrics.get("elementary_word_ratio", 0)
                row["word_middle_ratio"] = w_metrics.get("middle_word_ratio", 0)
                row["word_high_ratio"] = w_metrics.get("high_word_ratio", 0)
                row["word_excluded_ratio"] = w_metrics.get("excluded_word_ratio", 0)
                row["word_unclassified_ratio"] = w_metrics.get("unclassified_word_ratio", 0)
                row["word_non_english_ratio"] = w_metrics.get("non_english_ratio", 0)
                row["word_sentence_elementary_ratio"] = w_metrics.get("elementary_sentence_ratio", 0)
                row["word_sentence_middle_plus_ratio"] = w_metrics.get("middle_plus_sentence_ratio", 0)
                row["word_sentence_high_2_ratio"] = w_metrics.get("high_2_sentence_ratio", 0)
                row["word_sentence_high_3_ratio"] = w_metrics.get("high_3_sentence_ratio", 0)
                row["word_sentence_above_high_school_ratio"] = w_metrics.get("over_high_sentence_ratio", 0)
        else:
            print(f"Warning: Words file missing for ISBN {isbn}")
            
        all_rows.append(row)
        
    df = pd.DataFrame(all_rows)
    
    # Calculate summary stats as requested
    summary = {
        "total_chapters": len(df),
        "total_words": int(df['word_count'].sum()) if 'word_count' in df.columns else 0,
        "total_verses": int(df['verse_count'].sum()) if 'verse_count' in df.columns else 0,
        "total_sentences": int(df['sentence_count'].sum()) if 'sentence_count' in df.columns else 0
    }
    
    # Check for NaNs as requested
    if df.isnull().values.any():
        print("CRITICAL WARNING: NaN values detected in the aggregated data!")
        nan_cols = df.columns[df.isnull().any()].tolist()
        print(f"Columns with NaN: {nan_cols}")
        
    return df, summary
