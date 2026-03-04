import requests
import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Library ID to Name Mapping based on Docs
LIB_NAME_MAP = {
    "111518": "강남구립일원라온영어도서관",
    "111373": "강서영어도서관",
    "111537": "광진어린이영어도서관",
    "127099": "달서구립달서영어도서관",
    "127095": "대구 서구 영어도서관",
    "111102": "동작영어마루도서관",
    "146173": "목포영어도서관",
    "148300": "밀양시립영어도서관",
    "126158": "부산광역시 동구어린이영어도서관",
    "126014": "부산영어도서관",
    "111259": "송파어린이영어작은도서관",
    "148301": "양산시립 영어도서관",
    "111461": "영어특성화도서관",
    "145134": "완주군립둔산영어도서관",
    "141119": "의정부영어도서관",
    "147157": "포항시립어린이영어도서관"
}

def save_result(lib_code, start_date, content):
    # Determine Library Name
    lib_name = LIB_NAME_MAP.get(lib_code, f"Unknown_Library_{lib_code}")
    
    # Extract Year and Month from start_date (YYYY-MM-DD)
    try:
        dt = datetime.strptime(start_date, "%Y-%m-%d")
        year_month = dt.strftime("%Y년 %m월")
    except ValueError:
        year_month = "날짜오류"

    # Define filename and directory
    filename = f"{lib_name} 장서 대출목록 ({year_month}).json"
    results_dir = os.path.join(os.getcwd(), "results", "data4library")
    
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
        
    file_path = os.path.join(results_dir, filename)
    
    # Save content
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            if isinstance(content, dict):
                json.dump(content, f, ensure_ascii=False, indent=4)
            else:
                f.write(content)
        print(f"File saved successfully: {file_path}")
        return file_path
    except Exception as e:
        print(f"Error saving file: {e}")
        return None

def fetch_library_holdings_and_loans(lib_code, start_date, end_date):
    api_key = os.getenv("DATA4LIBRARY_API_KEY")
    if not api_key:
        print("Error: DATA4LIBRARY_API_KEY not found in .env.")
        return None

    base_url = "https://data4library.kr/api/itemSrch"
    params = {
        "libCode": lib_code,
        "startDt": start_date,
        "endDt": end_date,
        "authKey": api_key,
        "format": "json"
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        
        try:
            return response.json()
        except ValueError:
            return response.text

    except requests.exceptions.RequestException as e:
        print(f"API Request Error: {e}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 fetch_library_holdings_and_loans.py <lib_code> [start_date] [end_date]")
        sys.exit(1)

    lib_code = sys.argv[1]
    
    # Logic for month-based default: 
    # Usually we look for the previous month's data. 
    # If it's March 4th, the default should be Feb 1st to Feb 28th/29th.
    if len(sys.argv) < 3:
        # Calculate last month
        today = datetime.now()
        year = today.year
        month = today.month - 1
        if month == 0:
            month = 12
            year -= 1
        
        start_date = f"{year}-{month:02d}-01"
        # Simplistic end of month (will work with the API as it filters by date range)
        import calendar
        last_day = calendar.monthrange(year, month)[1]
        end_date = f"{year}-{month:02d}-{last_day:02d}"
    else:
        start_date = sys.argv[2]
        end_date = sys.argv[3] if len(sys.argv) > 3 else start_date

    print(f"Fetching: {LIB_NAME_MAP.get(lib_code, lib_code)} ({start_date} ~ {end_date})")
    result = fetch_library_holdings_and_loans(lib_code, start_date, end_date)
    
    if result:
        save_result(lib_code, start_date, result)
    else:
        print("Failed to fetch data.")

if __name__ == "__main__":
    main()
