from scripts.generator import config
import random
from scripts.generator.factories import (
    CustomerFactory, ProductFactory, StoreFactory, InventoryFactory, PosTransactionFactory, OnlineOrderFactory
)
from scripts.generator.exporters import CsvExporter, JsonExporter, SqliteExporter

def generate_and_export(factory, count: int, filename: str, duplicate_rate: float = 0.0, exporter=CsvExporter) -> list[dict]:
    records = [
        factory.create_record(i) 
        for i in range(1, count + 1)
    ]
    if duplicate_rate > 0:
        num_dups = int(len(records) * duplicate_rate)
        records.extend(random.sample(records, k=num_dups))

    exporter.write(config.OUTPUT_DIR / filename, records)
    return records



def main():
    cfg = config.GeneratorConfig()

    db_path = config.OUTPUT_DIR / "omniflow_oltp.db"

    customers = generate_and_export(CustomerFactory(cfg), cfg.num_cust, "customers_master.csv")
    customer_ids = [s["customer_id"] for s in customers]

    stores = generate_and_export(StoreFactory(cfg), cfg.num_stores, "stores_master.csv")
    store_ids = [s["store_id"] for s in stores]

    products = generate_and_export(ProductFactory(cfg), cfg.num_products, "products_catalog.csv")
    product_ids = [s["product_id"]for s in products]

    inventory = generate_and_export(InventoryFactory(cfg, store_ids, product_ids), cfg.num_inventory, "inventory_snapshots.csv")

    pos_transaction = generate_and_export(PosTransactionFactory(cfg, store_ids, products, customer_ids), cfg.num_pos, "pos_store_transactions.csv", duplicate_rate=cfg.dirty_data_three_percent_ratio)

    order_online = generate_and_export(OnlineOrderFactory(cfg, products, customer_ids), cfg.num_online_orders,"orders_online.json", exporter=JsonExporter, duplicate_rate=cfg.dirty_data_ratio_second)

    SqliteExporter.write(db_path, "customers_master", customers)
    SqliteExporter.write(db_path, "stores_master", stores)
    SqliteExporter.write(db_path, "products_catalog", products)
    
if __name__ == "__main__":
    main()