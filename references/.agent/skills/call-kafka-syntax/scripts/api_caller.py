import os
import csv
import time
import requests
import logging
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
API_ENDPOINT = os.getenv("API_ENDPOINT", "/save_refined_text")
WAIT_INTERVAL_SECONDS = int(os.getenv("WAIT_INTERVAL_SECONDS", 120))
CSV_PATH = os.getenv("CSV_PATH")
VALIDATION_CSV_PATH = os.getenv("VALIDATION_CSV_PATH")

def call_api(file_path: str) -> bool:
    """
    FastAPI 서버의 /save_refined_text 엔드포인트를 호출합니다.
    """
    url = f"{API_BASE_URL}{API_ENDPOINT}"
    
    # 중복된 'text/' 제거 (CSV의 경로가 'text/...'로 시작하는 경우)
    if file_path.startswith("text/"):
        file_path = file_path[len("text/"):]
        
    payload = {"file_path": file_path}
    
    try:
        logger.info(f"API 호출: {file_path}")
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        logger.info(f"API 호출 완료: {file_path}")
        return True
    except Exception as e:
        logger.error(f"API 호출 실패: {file_path}, 오류: {e}")
        return False

def get_target_isbns():
    """
    typo_sentence_validation 파일에서 호출 대상 ISBN 목록을 가져옵니다.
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

def get_isbn_to_path_map():
    """
    마스터 CSV 파일에서 ISBN별 경로 매핑을 가져옵니다.
    """
    if not CSV_PATH or not os.path.exists(CSV_PATH):
        logger.error(f"Master CSV 파일을 찾을 수 없습니다: {CSV_PATH}")
        return {}
    
    mapping = {}
    with open(CSV_PATH, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            isbn = row.get('isbn')
            path = row.get('path')
            if isbn and path:
                mapping[isbn.strip()] = path.strip()
    return mapping

def main():
    target_isbns = get_target_isbns()
    if not target_isbns:
        logger.warning("호출할 대상 ISBN이 없습니다.")
        return

    logger.info(f"총 {len(target_isbns)}개의 고유 ISBN을 확인했습니다.")
    
    isbn_mapping = get_isbn_to_path_map()
    
    count = 0
    for isbn in sorted(list(target_isbns)):
        path = isbn_mapping.get(isbn)
        if not path:
            logger.warning(f"ISBN {isbn}에 해당하는 경로를 마스터 CSV에서 찾을 수 없습니다.")
            continue
        
        success = call_api(path)
        count += 1
        
        if success:
            if count < len(target_isbns):  # 마지막 호출이 아니면 대기
                logger.info(f"{WAIT_INTERVAL_SECONDS}초 대기 중 ({count}/{len(target_isbns)})...")
                time.sleep(WAIT_INTERVAL_SECONDS)
        else:
            logger.error(f"실패한 호출로 인해 다음 작업을 중단하지 않고 계속 진행합니다.")

if __name__ == "__main__":
    main()
