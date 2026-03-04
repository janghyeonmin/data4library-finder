#!/usr/bin/env python3
"""
추출된 성경 데이터를 TXT 및 XML 파일 포맷으로 변환하는 스크립트.
"""

import os
import json
import sys
import xml.etree.ElementTree as ET
from xml.dom import minidom

def prettify(elem):
    """
    XML 요소를 보기 좋게 정리된 문자열로 반환합니다.
    """
    rough_string = ET.tostring(elem, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="  ")

def generate_files(input_file, txt_dir, xml_dir):
    """
    JSON 레지스트리를 읽어 TXT와 XML 파일을 생성합니다.

    Args:
        input_file (str): 원본 JSON 레지스트리 파일 경로
        txt_dir (str): TXT 파일 저장 디렉토리
        xml_dir (str): XML 파일 저장 디렉토리
    """
    if not os.path.exists(input_file):
        print(f"Error: Input file not found at {input_file}")
        sys.exit(1)

    with open(input_file, 'r', encoding='utf-8') as f:
        chapters = json.load(f)

    os.makedirs(txt_dir, exist_ok=True)
    os.makedirs(xml_dir, exist_ok=True)

    for chapter in chapters:
        seq = chapter["sequence"]
        cid = chapter["id"]
        title = chapter["title"]
        verses = chapter["verses"]

        file_basename = f"{seq:03d}_{cid}"

        # 1. TXT 파일 생성
        txt_path = os.path.join(txt_dir, f"{file_basename}.txt")
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write(f"{title}\n\n")
            for verse in verses:
                f.write(f"{verse}\n")

        # 2. XML 파일 생성
        root = ET.Element("chapter")
        root.set("sequence", str(seq))
        root.set("id", cid)
        
        title_elem = ET.SubElement(root, "title")
        title_elem.text = title
        
        content_elem = ET.SubElement(root, "content")
        for verse in verses:
            # 1:1 같은 레퍼런스 추출 시도 (선택 사항이나 요청에 따라 맨 앞 숫자를 기준으로 처리 가능)
            ref_match = re.match(r'^(\d+:\d+)\s*(.*)', verse)
            v_elem = ET.SubElement(content_elem, "verse")
            if ref_match:
                v_elem.set("ref", ref_match.group(1))
                v_elem.text = ref_match.group(2)
            else:
                v_elem.text = verse

        xml_path = os.path.join(xml_dir, f"{file_basename}.xml")
        with open(xml_path, 'w', encoding='utf-8') as f:
            f.write(prettify(root))

    print(f"Successfully generated files for {len(chapters)} chapters in {txt_dir} and {xml_dir}")

import re # Needed for regex in generate_files

if __name__ == "__main__":
    INPUT = "results/build/raw_chapters.json"
    TXT_DIR = "results/txt"
    XML_DIR = "results/xml"
    generate_files(INPUT, TXT_DIR, XML_DIR)
