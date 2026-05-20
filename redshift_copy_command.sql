COPY clean_sales_data
FROM 's3://your-bucket-name/processed/clean_sales_data.csv'
IAM_ROLE 'arn:aws:iam::account-id:role/redshift-copy-role'
CSV
IGNOREHEADER 1;
