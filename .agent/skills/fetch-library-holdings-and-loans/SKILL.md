---
name: fetch-library-holdings-and-loans
description: Fetches monthly collection (holdings) and loan frequency data from the Data4Library API. Use this to analyze library assets and circulation trends.
---

# Library Holdings & Loan Data Skill

This skill provides an automated way to query the Data4Library API to retrieve both the full collection (holdings) and loan frequency data.

## When to use this skill
- Use this when you need to audit or retrieve lists of books/items from a specific library.
- Use this to check library holdings within a specific ingestion period.
- This is specifically calibrated for the English libraries listed in the documentation.

## How to use it
The skill utilizes a Python script that handles the API authentication using the `DATA4LIBRARY_API_KEY` from your `.env` file.

### Technical Grounding
- **Script Location**: `scripts/fetch_library_holdings_and_loans.py`
- **Execution**: `python3 scripts/fetch_library_holdings_and_loans.py <library_id> [start_date] [end_date]`
- **Storage Location**: `results/data4library/`
- **Filename Convention**: `<Library Name> 장서 대출목록 (YYYY년 MM월).json`
- **Dates Pattern**: YYYY-MM-DD
- **Default Behavior**: If dates are not provided, it defaults to the **previous month's** start and end dates (as the current month's collection data is typically finalized and available in the following month).

### Supported English Library IDs
| Library Name | ID |
| :--- | :--- |
| 강남구립일원라온영어도서관 | 111518 |
| 강서영어도서관 | 111373 |
| 광진어린이영어도서관 | 111537 |
| 달서구립달서영어도서관 | 127099 |
| 대구 서구 영어도서관 | 127095 |
| 동작영어마루도서관 | 111102 |
| 목포영어도서관 | 146173 |
| 밀양시립영어도서관 | 148300 |
| 부산광역시 동구어린이영어도서관 | 126158 |
| 부산영어도서관 | 126014 |
| 송파어린이영어작은도서관 | 111259 |
| 양산시립 영어도서관 | 148301 |
| 영어특성화도서관 | 111461 |
| 완주군립둔산영어도서관 | 145134 |
| 의정부영어도서관 | 141119 |
| 포항시립어린이영어도서관 | 147157 |

## Best Practices
- **Date Check**: Ensure `start_date` is earlier than `end_date`.
- **API Key**: Verify that `DATA4LIBRARY_API_KEY` is correctly set in the root `.env` file.
- **Rate Limiting**: Avoid making excessive requests in a short period to stay within API usage limits.
