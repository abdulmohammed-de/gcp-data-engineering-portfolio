# GCP Data Engineering Portfolio
**Abdul Mohammed | Senior Data Engineer | Phoenix, AZ**

## About
End-to-end GCP data engineering projects built during hands-on training.
10+ years of experience in financial data engineering (American Express).

## Projects

### 1. Python + BigQuery Pipeline
A complete data pipeline that:
- Reads employee data from a CSV file
- Transforms data — classifies salary tiers, calculates bonuses
- Loads transformed data into a partitioned BigQuery table
- Handles bad data gracefully with error logging

**Tech stack:** Python 3.12, BigQuery, google-cloud-bigquery

### 2. BigQuery Table Design
- Partitioned tables by date (DAY partitioning)
- Clustered tables for query optimization
- Cost optimization techniques

**Tech stack:** BigQuery SQL, INFORMATION_SCHEMA

## Skills Demonstrated
- Python data engineering (csv, google-cloud-bigquery)
- BigQuery — partitioning, clustering, window functions
- GCP — BigQuery, Google Cloud Storage
- Error handling and data validation
- Modular code structure

## Setup
```bash
pip install google-cloud-bigquery
gcloud auth application-default login
```
