from config import SCHEMA_MAPPING, COLUMN_CANDIDATES
from transform.utils import find_best_column


def apply_mapping(df, vendor):

    df = df.copy()

    # =========================
    # 🔹 Step 1: Static Mapping
    # =========================
    mapping = SCHEMA_MAPPING.get(vendor, {}) 
  
    if mapping:
        df = df.rename(columns=mapping) 

    # =========================
    # 🔹 Step 2: Dynamic Mapping 
    # =========================

    # SKU
    if 'sku' not in df.columns or df['sku'].isnull().all(): 
        col = find_best_column(df, COLUMN_CANDIDATES['sku']) 
        if col:
            df['sku'] = df[col]

    # Date
    if 'date' not in df.columns or df['date'].isnull().all():
        col = find_best_column(df, COLUMN_CANDIDATES['date'])
        if col:
            df['date'] = df[col]

    # Units
    if 'total_units' not in df.columns or df['total_units'].isnull().all():
        col = find_best_column(df, COLUMN_CANDIDATES['total_units'])
        if col:
            df['total_units'] = df[col]

    # Revenue
    if 'total_revenue' not in df.columns or df['total_revenue'].isnull().all():
        col = find_best_column(df, COLUMN_CANDIDATES['total_revenue'])
        if col:
            df['total_revenue'] = df[col]

    return df