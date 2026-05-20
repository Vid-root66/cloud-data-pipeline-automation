from config import PROCESSED_DATA_PATH


def load_data(data):
    data.to_csv(PROCESSED_DATA_PATH, index=False)
    return str(PROCESSED_DATA_PATH)
