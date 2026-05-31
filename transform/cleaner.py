import pandas as pd


def clean_data(df):

    print("df coloumn with datatypes before cleaning:", df.dtypes)  

    required_cols = ['sku', 'date', 'total_units', 'total_revenue']

    # Ensure all required columns exist
    for col in required_cols:
        if col not in df.columns:
            df[col] = None

    # Fill missing values
    df['total_units'] = pd.to_numeric(df['total_units'], errors='coerce').fillna(1) 

    df['total_revenue'] = pd.to_numeric(df['total_revenue'], errors='coerce').fillna(0)

    # Convert date
    df['date'] = pd.to_datetime(df['date'].astype(str),errors='coerce',dayfirst=True)

    # Drop invalid rows
    print("Before drop:", len(df))
    df = df.dropna(subset=['sku', 'date'])
    print("After drop:", len(df))


    return df