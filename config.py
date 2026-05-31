#  Base Paths
BASE_DATA_PATH = "data/"
OUTPUT_PATH = "output/"

#  File Validation Rules
INVALID_PREFIXES = ('.', '._', '~$')
INVALID_SUFFIXES = ('.tmp', '.db')

#  Fallback Column Candidates (for dynamic detection)
COLUMN_CANDIDATES = {
    "sku": ["sku", "item_id", "style_id", "SKU Number", "product_id", "SKU Code"],
    "date": ["date", "order_date", "txn_date", "Date", "order_created_date"],
    "total_units": ["units", "qty_sold", "quantity", "units_sold", "sales", "Total Qty", "Sales(Qty)"],
    "total_revenue": ["revenue", "mrp_revenue", "amount", "price", "mrp", "sales_value", "Gross Merchandise Value"]
} 

#  Final Expected Schema
REQUIRED_COLUMNS = ["sku", "date", "total_units", "total_revenue"]

#  Vendor Specific Schema Mapping + Transform Rules
SCHEMA_MAPPING = {

    "blinkit": {
        "mapping": {
            "item_id": "sku",
            "date": "date",
            "qty_sold": "total_units"
        },
        "date_column": "date"
    },

    "myntra": {
        "mapping": {
            "style_id": "sku",
            "order_created_date": "date",
            "sales": "total_units",
            "mrp_revenue": "total_revenue"
        },
        "date_column": "date"
    },

    "nykaa_online": {
        "mapping": {
            "SKU Code": "sku",
            "date": "date",
            "Total Qty": "total_units",

        },
        "date_column": "date"
    },

    "zepto": {
        "mapping": {
            "SKU Number": "sku",
            "Date": "date",
            "Sales (Qty) - Units": "total_units",
            "Gross Merchandise Value": "total_revenue"
        },
        "date_column": "date"
    }
}