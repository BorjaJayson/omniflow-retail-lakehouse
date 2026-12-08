from scripts.generator import config
from scripts.generator.factories import (CustomerFactory, ProductFactory, StoreFactory)
from scripts.generator.exporters import CsvExporter

def generate_and_export(factory, count: int, filename: str) -> list[dict]:
    records = [
        factory.create_record(i) 
        for i in range(1, count + 1)
    ]
    CsvExporter.write(config.OUTPUT_DIR / filename, records)
    return records



def main():
    cfg = config.GeneratorConfig()
    customers = generate_and_export(CustomerFactory(cfg), cfg.num_cust, "customers_master.csv")
    stores = generate_and_export(StoreFactory(cfg), cfg.num_stores, "stores_master.csv")
    products = generate_and_export(ProductFactory(cfg), cfg.num_products, "products_catalog.csv")

if __name__ == "__main__":
    main()