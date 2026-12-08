import random
from scripts.generator import config
from scripts.generator.base import BaseFactory


class CustomerFactory(BaseFactory):

    def create_record(self, cust_id: int) ->dict:
        raw_email = config.fake.email()
        return {
            "customer_id": f"CUST-{cust_id:010d}",
            "first_name": config.fake.first_name(),
            "last_name": config.fake.last_name(),
            "email": self.dirty.corrupt_email(raw_email, self.config.dirty_data_ratio),
            "mobile_number": self.dirty.maybe_null(config.fake.mobile_number(), self.config.dirty_data_ratio_second),
            "gender": self.dirty.maybe_null(random.choice(config.CUSTOMER_GENDER_IDENTITY), self.config.dirty_data_ratio_second),
            "birth_date": config.fake.date_of_birth(minimum_age=18, maximum_age=65).strftime("%Y-%m-%d"),
            "barangay": config.fake.street_name(),
            "city": config.fake.city(),
            "province": config.fake.province(),
            "region": random.choice(config.REGIONS),
            "loyalty_tier": random.choice(config.CUSTOMER_LOYALTY_TIER),
            "loyalty_points_balance": random.randint(0, 10000),
            "total_lifetime_spent": round(random.uniform(0.00, 10000.00), 2),
            "customer_since_date": config.fake.date_between(start_date="-7y", end_date="today").strftime("%Y-%m-%d"),
        }

class StoreFactory(BaseFactory):

    def create_record(self, store_id: int) -> dict:
        store_format = random.choice(config.STORE_FORMATS)
        mall_location = (
            None if store_format == "CENTRAL_WAREHOUSE" else f"{config.fake.company()}"
        )
        active_pos = (
            0 if store_format == "CENTRAL_WAREHOUSE" else random.randint(2, 12)
        )
        min_sqm, max_sqm = config.STORE_AREA_RANGES[store_format]
        floor_area = random.randint(min_sqm, max_sqm)
        return {
            "store_id": f"STR-{store_id:010d}",
            "store_name": config.fake.company(),
            "store_format": store_format,
            "region": random.choice(config.REGIONS),
            "city": config.fake.city(),
            "mall_location": mall_location,
            "store_floor_area_sqm": floor_area,
            "opening_date": config.fake.date_between(start_date="-10y", end_date="today").strftime("%Y-%m-%d"),
            "active_pos_terminals_count": active_pos,
            "store_manager_id": f"MGR-{random.randint(1, 50):010d}",
            "is_open": 1 if random.random() < self.config.dirty_data_bool else 0
        }

class ProductFactory(BaseFactory):

    def create_record(self, product_id: int) -> dict:
        department = random.choice(config.PRODUCT_DEPARTMENTS)
        brand = random.choice(config.PRODUCT_BRANDS)
        category = random.choice(config.PRODUCT_CATEGORY_MAP[department])
        subcategory = random.choice(["Standard", "Pro", "Gaming", "Enterprise"])
        unit_cost = round(random.uniform(200.00, 6000.00), 2)

        return {
            "product_id": f"PROD-{product_id:010d}",
            "sku": f"{department[:3]}-{brand.upper()}-{product_id:06d}",
            "barcode_upc": config.fake.ean13(),
            "product_name": f"{brand} {category} {subcategory}{random.randint(100, 999)}",
            "brand": brand,
            "department": department,
            "category": category,
            "subcategory": subcategory,
            "unit_cost": unit_cost,
            "msrp_price": round(unit_cost * random.uniform(1.15, 1.40), 2),
            "supplier_id": f"SUP-{random.randint(1, 1000000):010d}",
            "warranty_months": random.choice([6, 12, 24, 36]),
            "is_fragile": 1 if random.random() < self.config.dirty_data_bool else 0,
            "is_active": 1 if random.random() < self.config.dirty_data_bool else 0,
            "created_at": config.fake.date_time_between(start_date="-10y", end_date="now").isoformat()
        }

class InventoryFactory(BaseFactory):

    def create_record(self, store_ids: list[str], product_ids: list[str]) -> dict:
        stock_on_hand = random.randint(0, 200)
        reserved = random.randint(0, min(10, stock_on_hand))
        available = stock_on_hand - reserved

        return {
            "snapshot_date": config.fake.date_between(start_date="-7d", end_date="today").isoformat(),
            "store_id": random.choice(store_ids),
            "product_id": random.choice(product_ids),
            "stock_on_hand": self.dirty.maybe_negative(stock_on_hand, self.config.dirty_data_negative),
            "reserved_order_qty": reserved,
            "available_qty": available,
            "reorder_threshold_qty": random.choice([10, 15, 20, 30]),
            "safety_stock_qty": random.choice([5, 10]),
            "last_restock_date": self.dirty.maybe_null(config.fake.date_between(start_date="-30d", end_date="today").isoformat(),self.config.dirty_data_ratio_second),
            "is_out_of_stock": 1 if available <= 0 else 0
        }
        