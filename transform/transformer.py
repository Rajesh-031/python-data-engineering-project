from transform.mapper import apply_mapping
from transform.cleaner import clean_data
from transform.validator import validate_data
from transform.utils import extract_date_from_filename


class DataTransformer:

    def transform(self, vendor_data):

        transformed_data = {}

        for vendor, df in vendor_data.items():
            print(f"{vendor}: {df.columns.tolist()}")  # Debug: Check columns before transformation

            print(f"\n Transforming: {vendor}")

            # =========================
            # Step 1: Mapping
            # =========================
            df = apply_mapping(df, vendor)

            # =========================
            # Step 2: Vendor Logic
            # =========================
            df = self.vendor_specific_logic(df, vendor)

            # =========================
            # Step 3: Cleaning
            # =========================
            df = clean_data(df)

            # =========================
            # Step 4: Validation
            # =========================
            df = validate_data(df)

            # Add data source
            df['data_source'] = vendor

            transformed_data[vendor] = df

        return transformed_data

    #  Vendor-specific handling
    def vendor_specific_logic(self, df, vendor):

        # Handle missing date from filename
        if ('date' not in df.columns or df['date'].isnull().all()) and 'source_file' in df.columns:
            df['date'] = df['source_file'].apply(extract_date_from_filename)
        
        # Blinkit revenue fix 
        if vendor == "blinkit" and 'total_revenue' in df.columns:
            if 'qty_sold' in df.columns and 'mrp' in df.columns:
                df['total_revenue'] = df['qty_sold'] * df['mrp']

        # Myntra date fix (int → string)
        if vendor == "myntra" and 'date' in df.columns:
            df['date'] = df['date'].astype(str)

        #  Nykaa SKU and revenue handling 
        if vendor == "nykaa_online":
            if 'sku' not in df.columns or df['sku'].isnull().all():
                df['sku'] = df.get('Display Name')
            elif 'total_revenue' not in df.columns or df['total_revenue'].isnull().all():
                if 'Selling Price' in df.columns and 'total_units' in df.columns:
                    df['total_revenue'] = df['Selling Price'] * df['total_units']

        return df