import pandas as pd
import logging

def read_file(file_path, zip_handler_func):

    if file_path.endswith('.csv'): 
        return pd.read_csv(file_path)
    
    elif file_path.endswith('.json'):
        return pd.read_json(file_path)

    elif file_path.endswith('.xlsx'):
        return pd.read_excel(file_path)

    elif file_path.endswith('.parquet'):
        return pd.read_parquet(file_path)

    elif file_path.endswith('.zip'):
        return zip_handler_func(file_path)

    else:
        logging.warning(f"Unsupported format: {file_path}")
        return None