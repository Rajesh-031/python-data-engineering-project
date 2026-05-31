import os


def save_vendor_outputs(vendor_data, base_output_path):

    os.makedirs(base_output_path, exist_ok=True)

    for vendor, df in vendor_data.items():

        if df.empty:
            print(f"No data for {vendor}")
            continue

        file_path = os.path.join(
            base_output_path,
            f"{vendor}_final_daily_sales.csv"
        )

        df.to_csv(file_path, index=False)

        print(f"Saved: {file_path}")