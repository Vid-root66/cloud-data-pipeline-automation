from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "sales_data.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "clean_sales_data.csv"
LOG_FILE_PATH = BASE_DIR / "logs" / "pipeline_run.log"
