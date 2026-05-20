import pandas as pd


def transform_data(data):
    data = data.copy()
    data["quantity"] = data["quantity"].fillna(1)
    data["unit_price"] = data["unit_price"].fillna(data["unit_price"].median())
    data["quantity"] = data["quantity"].astype(int)
    data["order_date"] = pd.to_datetime(data["order_date"])
    data["total_amount"] = data["quantity"] * data["unit_price"]
    data["order_month"] = data["order_date"].dt.to_period("M").astype(str)
    data["region"] = data["region"].str.strip().str.title()
    data["product_category"] = data["product_category"].str.strip().str.title()
    data = data.drop_duplicates(subset=["order_id"])
    return data
