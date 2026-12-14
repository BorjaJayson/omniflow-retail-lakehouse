from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType,ArrayType
from src.utils.spark_session import get_spark_session, ingest_json_to_bronze

def ingest_online_orders_bronze(spark: SparkSession, raw_path: str, bronze_path: str) -> None:

    shipping_schema = StructType([
        StructField("street", StringType(), True),
        StructField("barangay", StringType(), True),
        StructField("city", StringType(), True),
        StructField("province", StringType(), True),
        StructField("postal_code", StringType(), True),
    ])

    item_schema = StructType([
        StructField("item_id", IntegerType(), True),
        StructField("product_id", StringType(), True),
        StructField("sku", StringType(), True),
        StructField("product_name", StringType(), True),
        StructField("quantity", IntegerType(), True),
        StructField("unit_cost", DoubleType(), True),
        StructField("unit_price", DoubleType(), True),
        StructField("line_discount", DoubleType(), True),
        StructField("line_tax", DoubleType(), True),
        StructField("line_total", DoubleType(), True), 
    ])

    schema = StructType([
        StructField("order_id", StringType(), True),
        StructField("order_number", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("order_status", StringType(), True),
        StructField("payment_method", StringType(), True),
        StructField("payment_status", StringType(), True),
        StructField("channel", StringType(), True),
        StructField("currency", StringType(), True),
        StructField("order_timestamp_utc", StringType(), True),
        StructField("updated_at_utc", StringType(), True),
        StructField("shipping_fee", DoubleType(), True), 
        StructField("shipping_address", shipping_schema, True),
        StructField("items", ArrayType(item_schema), True),
        StructField("voucher_code", StringType(), True),
        StructField("voucher_discount", DoubleType(), True),
        StructField("subtotal_amount", DoubleType(), True),
        StructField("tax_amount", DoubleType(), True),
        StructField("total_amount", DoubleType(), True),     
    ])
    ingest_json_to_bronze(spark, raw_path, bronze_path, schema)   

    
if __name__ == "__main__":
    spark = get_spark_session("BronzeOnlineOrders")
    ingest_online_orders_bronze( 
        spark,
        raw_path="data/raw/orders_online.json",
        bronze_path="data/delta/bronze/orders_online",
    )
    print("Bronze Online Orders complete!")