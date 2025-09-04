# Customer Data Pipeline

This project fetches customer data from the **Reqres API**, cleans and standardizes it, handles API errors with retries, and exports the results to JSON for analytics.

---

## Features
- Fetches all users with pagination
- Retries failed requests with exponential backoff (1s, 2s, 4s)
- Handles rate limits (429) and server errors (5xx)
- Transforms data into analytics-ready format
- Calculates data quality score (penalties for missing fields)
- Deduplicates customers (keeps highest-quality record)
- Exports sorted JSON with metadata (count, timestamp, quality summary)
- Includes tests for retry logic, transformations, duplicates, and edge cases

---

## Project Structure
customer_data_pipeline/
├── src/
│ ├── api_client.py
│ ├── data_processor.py
│ ├── exporter.py
│ └── main.py
├── tests/
│ ├── test_api_client.py
│ ├── test_data_processor.py
│ └── test_integration.py
├── requirements.txt
├── pytest.ini
└── README.md

---

## Setup
```bash
# create virtual environment
python -m venv .venv

# activate it
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# install dependencies
pip install -r requirements.txt
```
## Run the Pipeline
```bash
python -m src.main --api-key reqres-free-v1 --output sample_output.json --seed 42
```
## Run Tests
```bash
pytest -q
```
## Example Output
```json
{
  "metadata": {
    "total_customers": 12,
    "export_timestamp": "2025-09-04T15:30:00Z",
    "data_quality_summary": {
      "high_quality": 12,
      "medium_quality": 0,
      "low_quality": 0
    }
  },
  "customers": [
    {
      "customer_id": 1,
      "full_name": "George Bluth",
      "email_domain": "reqres.in",
      "engagement_level": "high",
      "activity_status": "active",
      "acquisition_channel": "website",
      "market_segment": "US-West",
      "customer_tier": "premium",
      "data_quality_score": 100
    }
  ]
}
```
## Notes
Default API key: reqres-free-v1
Randomized fields are stable if you pass --seed
Integration test hits the live Reqres API (optional)

