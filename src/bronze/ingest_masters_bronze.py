import sqlite3, uuid
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType
from src.utils.spark_session import get_spark_session, add_audit_columns

def ingest_masters_bronze(spark: SparkSession, db_path: str, bronze_base_path: str, tables: list[str]) -> None:
    """Ingest SQLite master tables into Bronze Delta tables."""

    with sqlite3.connect(db_path) as conn:
        for table in tables:
            cursor = conn.execute(f"SELECT * FROM {table}")
            cols = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()

            schema = StructType([
                StructField(c, StringType(), True)
                for c in cols
                ])
            df = spark.createDataFrame(rows, schema=schema)
            df_audited = add_audit_columns(df, str(uuid.uuid4()), source_name=f"sqlite:{table}")
            df_audited.write.format("delta").mode("append").save(f"{bronze_base_path}/{table}")
            print(f"Ingested {table} -> {bronze_base_path}/{table}")
    
if __name__ == "__main__":
    spark = get_spark_session("BronzeMaster")
    ingest_masters_bronze( 
        spark,
        db_path="data/raw/omniflow_oltp.db",
        bronze_base_path="data/delta/bronze/master",
        tables=["customers_master", "stores_master", "products_catalog"],
    )
    print("Bronze Masters complete!")