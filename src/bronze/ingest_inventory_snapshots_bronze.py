from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from src.utils.spark_session import get_spark_session, ingest_csv_to_bronze

def ingest_inventory_snapshots_bronze(spark: SparkSession, raw_path: str, bronze_path: str) -> None:
    schema = StructType([
        StructField("snapshot_id", StringType(), True),
        StructField("snapshot_date", StringType(), True),
        StructField("store_id", StringType(), True),
        StructField("product_id", StringType(), True),
        StructField("stock_on_hand", IntegerType(), True),
        StructField("reserved_order_qty", IntegerType(), True),
        StructField("available_qty", IntegerType(), True),
        StructField("reorder_threshold_qty", IntegerType(), True),
        StructField("safety_stock_qty", IntegerType(), True),
        StructField("last_restock_date", StringType(), True),
        StructField("is_out_of_stock", IntegerType(), True),       
    ])
    ingest_csv_to_bronze(spark, raw_path, bronze_path, schema)   

    
if __name__ == "__main__":
    spark = get_spark_session("BronzeIngestInventory")
    ingest_inventory_snapshots_bronze( 
        spark,
        raw_path="data/raw/inventory_snapshots.csv",
        bronze_path="data/delta/bronze/inventory_snapshots",
    )
    print("Bronze Inventory Snapshots complete!")