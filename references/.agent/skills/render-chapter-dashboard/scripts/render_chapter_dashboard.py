import json
import os
import argparse
from jinja2 import Environment, FileSystemLoader
from datetime import datetime

def calculate_summary(chapters):
    """
    Calculates summary statistics from the list of chapter records.
    
    Args:
        chapters (list): List of dictionaries containing chapter metrics.
        
    Returns:
        dict: Summary statistics including total chapters, words, verses, and sentences.
    """
    total_chapters = len(chapters)
    total_words = sum(c.get('word_count', 0) for c in chapters)
    total_verses = sum(c.get('verse_count', 0) for c in chapters)
    total_sentences = sum(c.get('sentence_count', 0) for c in chapters)
    
    return {
        "total_chapters": total_chapters,
        "total_words": total_words,
        "total_verses": total_verses,
        "total_sentences": total_sentences
    }

def render_html(json_path, template_dir, output_path, summary=None):
    """
    Renders the HTML dashboard using the provided JSON data and template.
    
    Args:
        json_path (str): Path to the aggregated chapter analysis JSON file.
        template_dir (str): Directory containing the dashboard_template.html.
        output_path (str): Path where the generated HTML should be saved.
        summary (dict, optional): Pre-calculated summary statistics.
    """
    # Load data from the physical JSON file to ensure it is the source of truth
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Data source JSON not found: {json_path}")
        
    print(f"Loading data from: {json_path}")
    with open(json_path, 'r', encoding='utf-8') as f:
        data_records = json.load(f)

    # If summary is not provided, calculate it from the data
    if summary is None:
        print("Calculating summary statistics...")
        summary = calculate_summary(data_records)

    print(f"Loading template from: {template_dir}")
    env = Environment(loader=FileSystemLoader(template_dir))
    try:
        template = env.get_template('dashboard_template.html')
    except Exception as e:
        raise RuntimeError(f"Failed to load template 'dashboard_template.html' from {template_dir}: {e}")
    
    html_content = template.render(
        chapters=data_records,
        summary=summary,
        generated_at=datetime.now().strftime("%Y-%m-%d %H:%M")
    )
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Successfully exported HTML dashboard: {output_path}")

def main():
    """
    Main entry point for the chapter dashboard rendering skill.
    Handles path resolution and coordinates the rendering process.
    """
    # Base directory of the project (relative to this script Location)
    # Location: .agent/skills/render-chapter-dashboard/scripts/render_chapter_dashboard.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, "../../../.."))
    
    # Default paths
    default_json = os.path.join(project_root, "results/chapters/king_james_bible_chapter_analysis_2022.json")
    default_output = os.path.join(project_root, "results/chapters/king_james_bible_chapter_analysis_2022.html")
    default_template_dir = os.path.join(script_dir, "../resources/templates")
    
    parser = argparse.ArgumentParser(description="Render KJV Bible Chapter Analysis Dashboard")
    parser.add_argument("--json", default=default_json, help=f"Path to input JSON (default: {default_json})")
    parser.add_argument("--output", default=default_output, help=f"Path to output HTML (default: {default_output})")
    parser.add_argument("--template-dir", default=default_template_dir, help="Directory containing templates")
    
    args = parser.parse_args()
    
    print("\n--- King James Bible Chapter Dashboard Renderer ---")
    
    try:
        render_html(args.json, args.template_dir, args.output)
        print("Done.\n")
    except Exception as e:
        print(f"\nCRITICAL ERROR: {e}")
        import sys
        sys.exit(1)

if __name__ == "__main__":
    main()
