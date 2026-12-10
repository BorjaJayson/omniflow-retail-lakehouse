import random
from datetime import timedelta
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

    def __init__(self, config: config.GeneratorConfig, store_ids: list[str], product_ids: list[str]) -> None:
        super().__init__(config)
        self.store_ids = store_ids
        self.product_ids = product_ids

    def create_record(self, inventory_id: int) -> dict:
        stock_on_hand = 0 if random.random() < self.config.dirty_data_ten_percent_ratio else random.randint(1, 200)
        reserved = random.randint(0, min(10, stock_on_hand))
        available = stock_on_hand - reserved

        return {
            "snapshot_id": f"INV-{inventory_id:010d}",
            "snapshot_date": config.fake.date_between(start_date="-7d", end_date="today").isoformat(),
            "store_id": random.choice(self.store_ids),
            "product_id": random.choice(self.product_ids),
            "stock_on_hand": self.dirty.maybe_negative(stock_on_hand, self.config.dirty_data_negative_ratio),
            "reserved_order_qty": reserved,
            "available_qty": available,
            "reorder_threshold_qty": random.choice([10, 15, 20, 30]),
            "safety_stock_qty": random.choice([5, 10]),
            "last_restock_date": self.dirty.maybe_null(config.fake.date_between(start_date="-30d", end_date="today").isoformat(),self.config.dirty_data_ratio_second),
            "is_out_of_stock": 1 if available <= 0 else 0
        }

class PosTransactionFactory(BaseFactory):
    def __init__(
        self, 
        config: config.GeneratorConfig,
        store_ids: list[str],
        products: list[dict],
        customer_ids: list[str]
    ) -> None:
        super().__init__(config)
        self.store_ids = store_ids
        self.products = products
        self.customer_ids = customer_ids

    def create_record(self, pos_id: int) -> dict:

        store_id = random.choice(self.store_ids)
        product = random.choice(self.products)
        customer_id = random.choice(self.customer_ids)
        quantity = random.randint(1, 5)
        unit_price = product["msrp_price"]
        gross = quantity * unit_price
        discount_type = random.choice(config.POS_DISCOUNT_TYPES)
        discount_amount = 0.0 if discount_type is None else round(gross * 0.10, 2)
        total_due = round(gross - discount_amount, 2)
        vatable_sales = round(total_due / 1.12, 2)
        vat_amount = round(vatable_sales * 0.12, 2)
        vat_exempt_sales = vatable_sales if discount_type in ("SENIOR", "PWD") else 0.0
        payment_type = random.choice(config.POS_PAYMENT_TYPES)
        tendered_amount = total_due if payment_type != "CASH" else round(total_due + random.choice([0, 50, 100, 500]), 2)
        change_amount = round(tendered_amount - total_due, 2)
        return {
            "pos_transaction_id": f"POS-{pos_id:010d}",
            "receipt_number": f"OR-{config.fake.year()}-{pos_id:06d}",
            "store_id": store_id,
            "terminal_id": f"POS-REG-{random.randint(1, 12):02d}",
            "cashier_id": f"CASH-{random.randint(1, 50):04d}",
            "customer_loyalty_id": self.dirty.maybe_null(customer_id, self.config.dirty_data_thirty_percent_ratio),
            "product_id": product["product_id"],
            "sku":product["sku"],
            "quantity": self.dirty.maybe_negative(quantity, self.config.dirty_data_negative_ratio),
            "unit_price": self.dirty.maybe_negative(unit_price, self.config.dirty_data_negative_ratio),
            "discount_type":self.dirty.corrupt_text(discount_type, self.config.dirty_data_ten_percent_ratio),
            "discount_amount": discount_amount,
            "vatable_sales": vatable_sales,
            "vat_amount": vat_amount,
            "vat_exempt_sales": vat_exempt_sales,
            "total_due": total_due,
            "tendered_amount": tendered_amount,
            "change_amount": change_amount,
            "payment_type": self.dirty.corrupt_text(payment_type, self.config.dirty_data_ten_percent_ratio),
            "transaction_timestamp": config.fake.date_time_between(start_date="-90d", end_date="now").isoformat()
        }
class OnlineOrderFactory(BaseFactory):

    def __init__(
        self, 
        config: config.GeneratorConfig,
        products: list[dict],
        customer_ids: list[str]
    ) -> None:
        super().__init__(config)
        self.products = products
        self.customer_ids = customer_ids

    def create_record(self, order_id: int) -> dict:

        shipping_address = {
            "street": config.fake.street_address(),
            "barangay": config.fake.street_name(),
            "city": config.fake.city(),
            "province": config.fake.province(),
            "postal_code": config.fake.postcode()
        }
        items = []
        for item_idx in range(1, random.randint(1, 4) + 1):
            prod = random.choice(self.products)
            qty = random.randint(1, 3)
            unit_price = prod["msrp_price"]
            line_total = round(qty * unit_price, 2)
            items.append({
                "item_id": item_idx,
                "product_id": prod["product_id"],
                "sku": prod["sku"],
                "product_name": prod["product_name"],
                "quantity": qty,
                "unit_cost": prod["unit_cost"],
                "unit_price": unit_price,
                "line_discount": 0.0,
                "line_tax": round((line_total / 1.12) * 0.12, 2),
                "line_total": line_total,
            })
        customer_id = random.choice(self.customer_ids)
        order_ts = config.fake.date_time_between("-90d", "now")
        voucher_code = self.dirty.maybe_null(random.choice(config.ONLINE_VOUCHER_CODES), self.config.dirty_data_seventy_percent_ratio)
        voucher_discount = 0.0 if voucher_code is None else 100.0
        subtotal_amount = round(sum(item["line_total"]for item in items), 2)
        shipping_fee = random.choice([0.0, 50.0, 100.0, 150.0, 200.0, 250.0, 500.0])
        tax_amount = round((subtotal_amount / 1.12) * 0.12, 2)
        total_amount = self.dirty.maybe_negative(round(subtotal_amount + shipping_fee - voucher_discount, 2), 0.02)
        return {
            "order_id": f"ORD-ONLINE-{order_id:010d}",
            "order_number": f"ONL-{order_ts.year}-{order_id:06d}",
            "customer_id": self.dirty.maybe_null(customer_id, self.config.dirty_data_three_percent_ratio),
            "order_status": random.choice(config.ORDER_ORDER_STATUS),
            "payment_method": random.choice(config.ORDER_PAYMENT_METHOD),
            "payment_status": random.choice(config.ORDER_PAYMENT_STATUS),
            "channel": random.choice(config.ORDER_ONLINE_CHANNELS),
            "currency": random.choice(config.ORDER_CURRENCY),
            "order_timestamp_utc": order_ts.isoformat() + "Z",
            "updated_at_utc": (order_ts + timedelta(minutes=random.randint(5, 120))).isoformat() + "Z",
            "shipping_fee": shipping_fee,
            "shipping_address": shipping_address,
            "items": items,
            "voucher_code": voucher_code,
            "voucher_discount": voucher_discount,
            "subtotal_amount": subtotal_amount,
            "tax_amount": tax_amount,
            "total_amount": total_amount 
        }