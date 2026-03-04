import os
import csv
import logging
from datetime import datetime, date, timedelta
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

GRAMMAR_2022_JSON_OUTPUT_DIR = os.getenv("GRAMMAR_2022_JSON_OUTPUT_DIR", "/Volumes/OCR/2022/grammar/json")
CSV_PATH = os.getenv("CSV_PATH")
VALIDATION_CSV_PATH = os.getenv("VALIDATION_CSV_PATH")
RESULTS_DIR = os.getenv("RESULTS_DIR", "./results/build")

def check_file_status(isbn: str):
    """
    Check if grammar_2022_{isbn}.json exists and its modification date.
    """
    file_name = f"grammar_2022_{isbn}.json"
    file_path = os.path.join(GRAMMAR_2022_JSON_OUTPUT_DIR, file_name)
    
    if not os.path.exists(file_path):
        return "Not Found", None
    
    mtime = os.path.getmtime(file_path)
    mtime_dt = datetime.fromtimestamp(mtime)
    mtime_date = mtime_dt.date()
    
    current_date = date.today()
    yesterday_date = current_date - timedelta(days=1)
    
    # Requirement: Same day or next day of the call.
    is_recent = mtime_date >= yesterday_date
    status = "Processed" if is_recent else "Old Result"
    
    return status, mtime_dt.strftime("%Y-%m-%d %H:%M:%S")

def get_target_isbns():
    """
    Validation CSV 파일에서 호출 대상 ISBN 목록을 가져옵니다.
    """
    if not VALIDATION_CSV_PATH or not os.path.exists(VALIDATION_CSV_PATH):
        logger.error(f"Validation CSV 파일을 찾을 수 없습니다: {VALIDATION_CSV_PATH}")
        return set()
    
    isbns = set()
    with open(VALIDATION_CSV_PATH, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            isbn = row.get('isbn')
            if isbn:
                isbns.add(isbn.strip())
    return isbns

def get_isbn_to_metadata_map():
    """
    마스터 CSV 파일에서 ISBN별 메타데이터를 가져옵니다.
    """
    if not CSV_PATH or not os.path.exists(CSV_PATH):
        logger.error(f"Master CSV 파일을 찾을 수 없습니다: {CSV_PATH}")
        return {}
    
    mapping = {}
    with open(CSV_PATH, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            isbn = row.get('isbn')
            if isbn:
                mapping[isbn.strip()] = row
    return mapping

def main():
    target_isbns = get_target_isbns()
    if not target_isbns:
        logger.warning("확인할 대상 ISBN이 없습니다.")
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)
    report_filename = f"kafka_syntax_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    report_path = os.path.join(RESULTS_DIR, report_filename)
    
    metadata_map = get_isbn_to_metadata_map()
    results = []
    
    logger.info(f"결과 확인 시작: {len(target_isbns)}개의 ISBN")
    
    for isbn in sorted(list(target_isbns)):
        status, mtime_str = check_file_status(isbn)
        
        row = metadata_map.get(isbn, {"isbn": isbn, "path": "N/A"})
        # 딕셔너리 복사본 생성하여 수정
        result_row = row.copy()
        result_row['check_status'] = status
        result_row['last_modified'] = mtime_str or "N/A"
        results.append(result_row)
            
    # Save report
    if results:
        fieldnames = results[0].keys()
        with open(report_path, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
        
        logger.info(f"리포트 생성 완료: {report_path}")
    else:
        logger.warning("처리할 결과가 없습니다.")

if __name__ == "__main__":
    main()
