CREATE TABLE IF NOT EXISTS clean_sales_data (
    order_id INT,
    customer_id VARCHAR(20),
    order_date DATE,
    product_category VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(10,2),
    payment_method VARCHAR(50),
    region VARCHAR(50),
    total_amount DECIMAL(10,2),
    order_month VARCHAR(20)
);
