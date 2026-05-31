import pandas as pd


def aggregate_data(transformed_data):

    vendor_final_data = {}

    for vendor, df in transformed_data.items():

        if df.empty:
            continue

        # Keep required columns
        df = df[['date', 'sku', 'total_units', 'total_revenue', 'data_source']]

        # print(df.head())  # Preview
        print(vendor)
        print(df[['total_units', 'total_revenue']].sum())  # Debug: Check numeric columns

        # Aggregate
        agg_df = df.groupby(
            ['date', 'sku', 'data_source'],
            as_index=False
        ).agg({
            'total_units': 'sum',
            'total_revenue': 'sum'
        })

        vendor_final_data[vendor] = agg_df

    return vendor_final_data