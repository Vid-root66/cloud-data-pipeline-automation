def validate_data(data):
    checks = {}
    checks["total_rows"] = len(data)
    checks["missing_order_id"] = int(data["order_id"].isna().sum())
    checks["missing_customer_id"] = int(data["customer_id"].isna().sum())
    checks["negative_amount"] = int((data["total_amount"] < 0).sum())
    checks["duplicate_orders"] = int(data.duplicated(subset=["order_id"]).sum())
    checks["status"] = "passed"

    if checks["missing_order_id"] > 0:
        checks["status"] = "failed"
    if checks["missing_customer_id"] > 0:
        checks["status"] = "failed"
    if checks["negative_amount"] > 0:
        checks["status"] = "failed"
    if checks["duplicate_orders"] > 0:
        checks["status"] = "failed"

    return checks
