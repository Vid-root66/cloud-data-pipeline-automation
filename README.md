# Cloud Data Pipeline Automation

This project is a simple data engineering pipeline built using Python, SQL, and AWS-style storage concepts. The pipeline reads raw business data, cleans and transforms it, validates the data, and prepares it for loading into a warehouse table.

## Project Goal

The goal of this project is to automate a basic ETL workflow for reporting and analytics. It shows how raw data can be processed into a clean format that can be used by analysts or dashboards.

## Tools Used

- Python
- SQL
- Pandas
- AWS S3 concept
- Amazon Redshift concept
- Git

## Project Structure

```text
cloud-data-pipeline-automation/
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── sql/
├── src/
├── README.md
└── requirements.txt
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/pipeline.py
```

## Pipeline Steps

1. Read raw sales data
2. Clean missing and invalid values
3. Create calculated columns
4. Validate row count and null values
5. Save processed data
6. Prepare SQL load script for warehouse table

## Output

The final cleaned file will be saved in:

```text
data/processed/clean_sales_data.csv
```

## Summary

This project helped me understand how automated ETL pipelines work, how data quality checks are added, and how clean datasets are prepared for reporting workflows.
