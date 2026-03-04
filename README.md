# Library Finder

한국 내 영어 도서관의 장서 목록을 찾고 분석하기 위한 전문 도구입니다.

## 데이터 소스 및 API
이 프로젝트는 **국립중앙도서관**에서 제공하는 **정보나루(Data4Library) API**를 활용합니다.

### 정보
- **제공 데이터**: 도서관별 월간 전체 장서 목록 및 대출 빈도.
- **갱신 주기**: 월간 (매월 1회 업데이트).
- **공개 범위**: 장서 / 대출.
- **제공 포맷**: TEXT API.

### 저작권 및 이용 조건
- **제공 기관**: 국립중앙도서관.
- **이용 허락 조건**: 저작자 표시 (CC BY).
- **이용 안내**: 본 데이터를 연구나 애플리케이션에 사용할 때는 반드시 저작자를 표시해 주세요.

## 프로젝트 구조
- `.agent/`: 자동화된 데이터 처리를 위한 커스텀 에이전트 스킬 및 워크플로우.
- `data/`: 수집된 도서관 데이터셋의 로컬 저장소.
    - `data/data4library/loans/{YYYYMM}/`: 원본 대출 데이터 CSV 파일.
- `docs/`: API 명세 및 도서관 메타데이터 문서.

## 대출 데이터 스키마 매핑
대출 목록 CSV의 열 이름은 다음과 같이 한국어에서 영어(snake_case)로 매핑됩니다.

| 한국어 헤더 | 영어 헤더 (snake_case) |
| :--- | :--- |
| 번호 | number |
| ISBN | isbn |
| 세트 ISBN | set_isbn |
| 도서명 | title |
| 저자 | author |
| 출판사 | publisher |
| 발행년도 | publication_year |
| 부가기호 | addition_code |
| 권 | volume |
| 주제분류번호 | classification_number |
| 도서권수 | book_count |
| 대출건수 | loan_count |
| 등록일자 | registration_date |
