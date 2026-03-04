#!/usr/bin/env python3
"""
성경 HTML 파일에서 챕터별 내용을 추출하여 JSON 레지스트리를 생성하는 스크립트.
이 스크립트는 Project Gutenberg 스타일의 성경 HTML을 파싱합니다.
"""

import os
import re
import json
import sys

def extract_chapters(source_file, output_file):
    """
    HTML 파일에서 챕터를 추출하여 JSON 포맷으로 저장합니다.

    Args:
        source_file (str): 소스 HTML 파일 경로
        output_file (str): 결과 JSON 파일 저장 경로
    """
    if not os.path.exists(source_file):
        print(f"Error: Source file not found at {source_file}")
        sys.exit(1)

    with open(source_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # <div class="chapter"> 블록별로 분할
    # Note: The first split part might be header info, so we skip it if it doesn't contain a chapter.
    raw_chapters = re.split(r'<div class="chapter">', content)
    
    extracted_data = []
    sequence = 1

    for raw_chapter in raw_chapters:
        # <h2> 태그 내의 ID와 제목 추출
        # Pattern: <h2><a id="ID"></a>TITLE</h2>
        match = re.search(r'<h2><a id="([^"]+)"></a>(.*?)</h2>', raw_chapter, re.DOTALL)
        if not match:
            continue

        chapter_id = match.group(1)
        chapter_title = match.group(2).strip()
        chapter_title = re.sub(r'<[^>]+>', '', chapter_title) # Remove any nested tags in title
        
        # <p> 태그 내의 구절 추출
        #verses = re.findall(r'<p>(.*?)</p>', raw_chapter, re.DOTALL)
        # Some verses might have line breaks within <p> tags, cleaning is needed.
        verses_raw = re.findall(r'<p>\s*(.*?)\s*</p>', raw_chapter, re.DOTALL)
        
        cleaned_verses = []
        for v in verses_raw:
            # HTML 태그 제거
            text = re.sub(r'<[^>]+>', '', v)
            text = re.sub(r'\s+', ' ', text).strip()
            
            # 한 문단 내에 여러 절이 있는지 확인 (예: 1:14 ... 1:15 ...)
            # 절 번호 패턴: 숫자:숫자
            # re.split을 사용하여 절 번호를 기준으로 나누되, 번호를 유지하기 위해 괄호 사용
            parts = re.split(r'(\d+:\d+)', text)
            
            current_verse = ""
            for part in parts:
                if re.match(r'^\d+:\d+$', part):
                    if current_verse:
                        cleaned_verses.append(current_verse.strip())
                    current_verse = part
                else:
                    current_verse += part
            
            if current_verse:
                cleaned_verses.append(current_verse.strip())

        # Skip chapters with no verses (e.g., table of contents or section headers)
        if not cleaned_verses:
            continue

        extracted_data.append({
            "sequence": sequence,
            "id": chapter_id.lower(),
            "title": chapter_title,
            "verses": cleaned_verses
        })
        sequence += 1

    # Ensure result directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(extracted_data, f, ensure_ascii=False, indent=2)

    print(f"Successfully extracted {len(extracted_data)} chapters to {output_file}")

if __name__ == "__main__":
    SOURCE = "data/raw/pg10-images.html"
    OUTPUT = "results/build/raw_chapters.json"
    extract_chapters(SOURCE, OUTPUT)
