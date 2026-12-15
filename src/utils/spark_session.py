import uuid
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession, DataFrame, functions as F
from pyspark.sql.types import StructType
import os, sys

def get_spark_session(app_name: str = "OmniFlowLakehouse") -> SparkSession:
    """Create a local SparkSession with Delta Lake support enabled."""

    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
    os.environ["HADOOP_HOME"] = r"C:\hadoop"
    if r"C:\hadoop\bin" not in os.environ["PATH"]:
        os.environ["PATH"] = r"C:\hadoop\bin;" + os.environ["PATH"]

    builder = (
        SparkSession.builder.appName(app_name)
         .master("local[2]")
         .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
         .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
         .config("spark.driver.host", "127.0.0.1")
         .config("spark.driver.bindAddress", "127.0.0.1")
         .config("spark.driver.memory", "4g")
    )
    return configure_spark_with_delta_pip(builder).getOrCreate()

def add_audit_columns(df: DataFrame, batch_id: str, source_name: str | None = None) -> DataFrame:
    """Attach standard Bronze audit metadata columns."""
    source_col = F.lit(source_name) if source_name else F.col("_metadata.file_path")
    return (
        df.withColumn("_ingested_at", F.current_timestamp())
          .withColumn("_source_file_name", source_col)
          .withColumn("_batch_id", F.lit(batch_id))
    )

def ingest_csv_to_bronze(spark: SparkSession, raw_path: str, bronze_path: str, schema: StructType) -> None:
    """Read raw CSV with explicit schema, add audit columns, and append to Bronze Delta."""
    df = spark.read.schema(schema).option("header", True).csv(raw_path)
    df_audited = add_audit_columns(df, str(uuid.uuid4()))
    df_audited.write.format("delta").mode("append").save(bronze_path)

def ingest_json_to_bronze(spark: SparkSession, raw_path: str, bronze_path: str, schema: StructType) -> None:
    """Read raw JSON with explicit schema, add audit columns, and append to Bronze Delta."""
    df = spark.read.schema(schema).option("multiline", True).json(raw_path)
    df_audited = add_audit_columns(df, str(uuid.uuid4()))
    df_audited.write.format("delta").mode("append").save(bronze_path)