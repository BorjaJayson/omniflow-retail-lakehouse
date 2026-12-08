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

@dataclass(frozen=True)
class GeneratorConfig:
    num_cust: int = 10000
    num_stores: int = 50
    num_products: int = 1000
    num_inventory: int = 10000
    dirty_data_ratio: float = 0.15
    dirty_data_ratio_second: float = 0.05
    dirty_data_bool: float = 0.90
    dirty_data_negative: float = 0.02