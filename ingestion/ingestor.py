import os
import pandas as pd
import logging

from ingestion.utils import is_valid_file
from ingestion.file_reader import read_file
from ingestion.zip_handler import handle_zip
from config import SCHEMA_MAPPING

class DataIngestor:

    def __init__(self, base_path):
        self.base_path = base_path

    def ingest(self):
        vendor_data = {}

        for vendor in os.listdir(self.base_path):
            vendor_path = os.path.join(self.base_path, vendor)

            if os.path.isdir(vendor_path):
                logging.info(f"Processing vendor: {vendor}")

                vendor_config = SCHEMA_MAPPING.get(vendor, {})
                df = self.process_vendor(vendor_path, vendor_config)

                if not df.empty:
                    vendor_data[vendor] = df

        return vendor_data

    def process_vendor(self, vendor_path, config):
        all_dfs = []
    
        for root, dirs, files in os.walk(vendor_path):

            dirs[:] = [d for d in dirs if not d.startswith('__MACOSX')]

            for file in files:

                if not is_valid_file(file):
                    continue

                file_path = os.path.join(root, file)

                try:
                    df = read_file(
                        file_path,
                        lambda zp: handle_zip(zp, read_file, is_valid_file)
                    )

                    if df is not None and not df.empty:
                        df = self.standardize_date(df, config)
                        df['source_file'] = file
                        all_dfs.append(df)

                except Exception as e:
                    logging.error(f"Error: {file_path} - {e}")

        if all_dfs:
            return pd.concat(all_dfs, ignore_index=True)

        return pd.DataFrame()

    def standardize_date(self, df, config):
        date_col = config.get("date_column", "date") 

        if date_col in df.columns:
            df[date_col] = pd.to_datetime(
                df[date_col].astype(str),
                errors='coerce',
                dayfirst=True
            )

            df = df[df[date_col].notna()]
            df[date_col] = df[date_col].dt.strftime('%Y-%m-%d')

        return df