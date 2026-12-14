from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from src.utils.spark_session import get_spark_session, ingest_csv_to_bronze


def ingest_pos_transactions_bronze(spark: SparkSession, raw_path: str, bronze_path: str) -> None:
    schema = StructType([
        StructField("pos_transaction_id", StringType(), True),
        StructField("receipt_number", StringType(), True),
        StructField("store_id", StringType(), True),
        StructField("terminal_id", StringType(), True),
        StructField("cashier_id", StringType(), True),
        StructField("customer_loyalty_id", StringType(), True),
        StructField("product_id", StringType(), True),
        StructField("sku", StringType(), True),
        StructField("quantity", IntegerType(), True),
        StructField("unit_price", DoubleType(), True),
        StructField("discount_type", StringType(), True),
        StructField("discount_amount", DoubleType(), True),
        StructField("vatable_sales", DoubleType(), True),
        StructField("vat_amount", DoubleType(), True),
        StructField("vat_exempt_sales", DoubleType(), True),
        StructField("total_due", DoubleType(), True),
        StructField("tendered_amount", DoubleType(), True),
        StructField("change_amount", DoubleType(), True),
        StructField("payment_type", StringType(), True),
        StructField("transaction_timestamp", StringType(), True),       
    ])
    ingest_csv_to_bronze(spark, raw_path, bronze_path, schema)

if __name__ == "__main__":
    spark = get_spark_session("BronzeIngestPOS")
    ingest_pos_transactions_bronze( 
        spark,
        raw_path="data/raw/pos_store_transactions.csv",
        bronze_path="data/delta/bronze/pos_transactions",
    )
    print("Bronze POS ingestion complete!")