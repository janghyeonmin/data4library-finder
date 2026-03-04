import json
import os
import re
from pathlib import Path

def generate_13_digit_id(book_seq: int, chapter_num: int) -> str:
    """
    13자리 ID 생성 규칙: 641 + 01(KJV) + 01(Version) + 0(Buffer) + BB(2) + CCC(3)
    
    Args:
        book_seq: 권 번호 (1-66)
        chapter_num: 장 번호
        
    Returns:
        13자리 ID 문자열
    """
    prefix = "641"
    kjv_code = "01"
    version = "01"
    buffer = "0"
    bb = f"{book_seq:02d}"
    ccc = f"{chapter_num:03d}"
    
    return f"{prefix}{kjv_code}{version}{buffer}{bb}{ccc}"

def clean_verse_text(text: str) -> str:
    """
    문장 시작부의 '장:절' 마커를 제거합니다. (예: '1:1 In the beginning' -> 'In the beginning')
    
    Args:
        text: 개별 구절 텍스트
        
    Returns:
        정제된 텍스트
    """
    # Pattern to match 'digit:digit ' at the start of the string
    return re.sub(r'^\d+:\d+\s+', '', text)

def adapt_bible_data(input_path: str, output_dir: str):
    """
    JSON 데이터를 읽어 장별로 분리하고 정제된 TXT 파일로 저장합니다.
    
    Args:
        input_path: raw_chapters.json 경로
        output_dir: 저장할 폴더 경로
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    os.makedirs(output_dir, exist_ok=True)
    
    stats = []
    
    for book in data:
        book_title = book['title']
        book_seq = book['sequence'] # 1-based
        verses = book['verses']
        
        # 장별로 그룹화 (verses 리스트를 다시 분석해야 함 - 현재 '1:1 ...' 형식이므로 첫 번째 숫자가 장 번호임)
        chapters_data = {}
        for verse in verses:
            chapter_num_match = re.match(r'^(\d+):', verse)
            if chapter_num_match:
                chapter_num = int(chapter_num_match.group(1))
                if chapter_num not in chapters_data:
                    chapters_data[chapter_num] = []
                chapters_data[chapter_num].append(clean_verse_text(verse))
        
        # 각 장을 파일로 저장
        book_chapter_count = len(chapters_data)
        book_verse_count = len(verses)
        
        # Create subfolder for each book (BB)
        book_dir = os.path.join(output_dir, f"{book_seq:02d}")
        os.makedirs(book_dir, exist_ok=True)
        
        for chapter_num, chapter_verses in chapters_data.items():
            file_id = generate_13_digit_id(book_seq, chapter_num)
            file_path = os.path.join(book_dir, f"{file_id}.txt")
            
            with open(file_path, 'w', encoding='utf-8') as out_f:
                out_f.write('\n'.join(chapter_verses))
                
        stats.append({
            "seq": book_seq,
            "title": book_title,
            "chapters": book_chapter_count,
            "verses": book_verse_count
        })
        
    return stats

def update_readme_with_stats(stats: list, readme_path: str):
    """
    README.md 파일에 ID 생성 규칙과 통계 테이블을 추가합니다.
    """
    with open(readme_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    rules_section = """
## 13-Digit ID Mapping Rules (Stage 2)
The text is split into chapter-level files with a 13-digit identifier.

| Prefix | KJV Code | Version | Buffer | Book (BB) | Chapter (CCC) |
|---|---|---|---|---|---|
| 641 | 01 | 01 | 0 | 01-66 | 001-150 |

**Example:** Genesis Chapter 1 -> `6410101001001`

## Scripture Statistics (KJV)
| Seq | Book Title | Chapters | Verses |
|---|---|---|---|
"""
    for item in stats:
        rules_section += f"| {item['seq']} | {item['title']} | {item['chapters']} | {item['verses']} |\n"
        
    # 만약 이미 기존에 통계 섹션이 있다면 교체하거나 아래에 추가
    if "## 13-Digit ID Mapping Rules" in content:
        # Simple replacement if exists
        pattern = re.compile(r"## 13-Digit ID Mapping Rules.*", re.DOTALL)
        content = pattern.sub(rules_section, content)
    else:
        content += "\n" + rules_section
        
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == "__main__":
    # Script is in .agent/skills/bible-adaptation-engine/scripts/
    # 5 parents to reach the git root
    PROJECT_ROOT = Path(__file__).parent.parent.parent.parent.parent
    INPUT_JSON = PROJECT_ROOT / "results" / "build" / "raw_chapters.json"
    OUTPUT_FOLDER = PROJECT_ROOT / "results" / "king_james"
    README_FILE = PROJECT_ROOT / "README.md"
    
    print("Starting Bible adaptation...")
    bible_stats = adapt_bible_data(str(INPUT_JSON), str(OUTPUT_FOLDER))
    print(f"Extraction complete. Total books: {len(bible_stats)}")
    
    print("Updating README.md with statistics...")
    update_readme_with_stats(bible_stats, str(README_FILE))
    print("Work complete.")
