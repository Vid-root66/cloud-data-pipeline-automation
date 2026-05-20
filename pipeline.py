from datetime import datetime
from extract import extract_data
from transform import transform_data
from validate import validate_data
from load import load_data
from config import LOG_FILE_PATH


def write_log(message):
    with open(LOG_FILE_PATH, "a") as file:
        file.write(f"{datetime.now()} - {message}\n")


def run_pipeline():
    write_log("Pipeline started")
    raw_data = extract_data()
    write_log(f"Extracted {len(raw_data)} rows")
    clean_data = transform_data(raw_data)
    write_log(f"Transformed {len(clean_data)} rows")
    validation_result = validate_data(clean_data)
    write_log(f"Validation result: {validation_result}")

    if validation_result["status"] == "failed":
        write_log("Pipeline failed during validation")
        raise ValueError("Data validation failed")

    output_path = load_data(clean_data)
    write_log(f"Processed data saved at {output_path}")
    write_log("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()
