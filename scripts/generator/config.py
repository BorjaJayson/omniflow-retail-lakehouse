from dataclasses import dataclass
from pathlib import Path
from faker import Faker


#GLOBAL CONSTANTS
OUTPUT_DIR = Path("data/raw")
fake = Faker("en_PH")
REGIONS = ["NCR", "CAR", "Region I", "Region II", "Region III", "Region IV-A", "Region IV-B", "Region V", "Region VI", "Region VII", "Region VIII", "Region IX", "Region X", "Region XI", "Region XII", "Region XIII"]


#CUSTOMER CONSTANTS
CUSTOMER_LOYALTY_TIER = ["BRONZE", "SILVER", "GOLD", "PLATINUM"]
CUSTOMER_GENDER_IDENTITY = ["M", "F", "OTHER"]


#STORE CONSTANTS
STORE_FORMATS = ["FLAGSHIP_STORE", "MALL_BRANCH", "EXPRESS_KIOSK", "CENTRAL_WAREHOUSE"]
STORE_AREA_RANGES = {
    "FLAGSHIP_STORE": (700, 1500),
    "MALL_BRANCH": (150, 600),
    "EXPRESS_KIOSK": (50, 120),
    "CENTRAL_WAREHOUSE": (1200, 2000),
}

#PRODUCT CONSTANTS
PRODUCT_DEPARTMENTS = ["COMPONENTS", "ACCESSORIES", "PERIPHERALS", "NETWORKING", "LAPTOPS"]
PRODUCT_BRANDS = ["ASUS", "ACER", "DELL", "HP", "LENOVO", "APPLE", "MSI", "RAZER", "LOGITECH", "SAMSUNG", "MICROSOFT", "CORSAIR"]
PRODUCT_CATEGORY_MAP = {
    "COMPONENTS": ["Graphics Cards", "Processors", "Motherboards", "RAM"],
    "PERIPHERALS": ["Keyboards", "Mouse", "Monitors", "Headsets"],
    "NETWORKING": ["Routers", "Switches", "Mesh WiFi"],
    "LAPTOPS": ["Gaming Laptops", "Ultrabooks", "Workstations"],
    "ACCESSORIES": ["USB Hubs", "Laptop Bags", "Thermal Paste"],
}

#POST TRANSACTIONS CONSTANTS
POS_DISCOUNT_TYPES = ["SENIOR", "PWD", "EMPLOYEE", "PROMO", None]
POS_PAYMENT_TYPES = ["CASH", "EPS_DEBIT", "QR_PH", "MAYA_TERMINAL", "GCASH_QR"]

#ORDER ONLINE TRANSACTIONS CONSTANTS
ORDER_ORDER_STATUS = ["PENDING", "CONFIRMED", "SHIPPED", "DELIVERED", "CANCELLED", "RETURNED"]
ORDER_CURRENCY = ["PHP"]
ORDER_PAYMENT_STATUS = ["PAID", "FAILED", "REFUNDED"]
ORDER_PAYMENT_METHOD = ["GCASH", "MAYA", "CREDIT_CARD", "COD", "SPAYLATER"]
ORDER_ONLINE_CHANNELS = ["MOBILE_APP_IOS", "MOBILE_APP_ANDROID", "WEB_STORE"]
ONLINE_VOUCHER_CODES = ["OMNI100", "FREESHIP", "VIP20"]


@dataclass(frozen=True)
class GeneratorConfig:
    num_cust: int = 10_000
    num_stores: int = 50
    num_products: int = 1000
    num_inventory: int = 10_000
    num_pos: int = 50_000
    num_online_orders: int = 20_000
    dirty_data_ratio: float = 0.15
    dirty_data_ratio_second: float = 0.05
    dirty_data_bool: float = 0.90
    dirty_data_negative_ratio: float = 0.02
    dirty_data_ten_percent_ratio: float = 0.10
    dirty_data_thirty_percent_ratio: float = 0.30
    dirty_data_three_percent_ratio: float = 0.03
    dirty_data_seventy_percent_ratio: float = 0.70