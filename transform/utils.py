import re
import pandas as pd


def find_best_column(df, candidates):

    valid_cols = []

    for col in candidates:
        if col in df.columns:
            non_null_count = df[col].notnull().sum() 
            valid_cols.append((col, non_null_count))

    if not valid_cols:
        return None

    # Choose column with max non-null values
    valid_cols.sort(key=lambda x: x[1], reverse=True) 
    
    return valid_cols[0][0]


def extract_date_from_filename(filename):

    match = re.search(r'(\d{2}-\d{2}-[A-Za-z]{3}-\d{4})', filename)

    if match:
        date_str = match.group(1)
        return pd.to_datetime(date_str, format="%m-%d-%b-%Y", errors='coerce') 
    
    return None