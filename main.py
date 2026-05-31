import logging
from config import BASE_DATA_PATH, OUTPUT_PATH
from ingestion.ingestor import DataIngestor
from transform.transformer import DataTransformer
from transform.aggregator import aggregate_data
from load.output_writer import save_vendor_outputs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    logging.info("--------------Data Processing Pipeline Started-----------------")

    # =========================
    # Step 1: Ingestion
    # =========================
    ingestor = DataIngestor(BASE_DATA_PATH)
    vendor_data = ingestor.ingest()

    # =========================
    # Step 2: Transformation
    # =========================
    transformer = DataTransformer()
    transformed_data = transformer.transform(vendor_data)

    # =========================
    # Step 3: Aggregation
    # =========================
    vendor_final_data = aggregate_data(transformed_data)

    # # Preview
    for vendor, df in vendor_final_data.items():
        print(f"\n ##### Final Data Preview: {vendor} #####")
        # print(df.head())

    # =========================
    # Step 4: Save Output
    # =========================
    save_vendor_outputs(vendor_final_data, OUTPUT_PATH)

    logging.info("--------------Pipeline Finished Successfully-----------------")


if __name__ == "__main__":
    run_pipeline()