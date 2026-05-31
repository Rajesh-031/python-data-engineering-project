
#  Data Pipeline Project (Multi-Vendor Sales Processing System)

# Overview

This project is a robust, modular data pipeline built in Python that processes raw B2B vendor data from multiple sources with different formats and schemas.

It performs:

 - Data ingestion from multiple vendors
 - Schema standardization
 - File validation (valid invalid files)
 - all file formats .csv, .json, .xlsx, .parquet file handled
 - Zip handling (if zip file receives)
 - Data cleaning & transformation including columns mapping,data cleaning
 - Derived metric calculation (business logic) to count orders and revenue
 - Output generation in csv 

---

#  Pipeline Architecture


RAW DATA (data/)
        ↓
INGESTION LAYER (ingestor.py)
        ↓
FILE READING LAYER (file_reader.py)
        ↓
ZIP HANDLER (zip_handler.py)
        ↓
VALIDATION LAYER (utils.py)
        ↓
TRANSFORMATION LAYER (transformer.py, mapper.py)
        ↓
DERIVE LOGIC (revenue calculation) vendor specific 
        ↓
CLEANING LAYER (cleaner.py)
        ↓
AGGREGATION LAYER (aggregator.py)
        ↓
OUTPUT FILES (output/)



Assuming data for each vendor is located at different folders in data root.

---

# Folder Structure


project/
│
├── data/                          # Raw vendor input data
│   ├── blinkit/
│   ├── myntra/
│   ├── nykaa_online/
│   ├── zepto/
│
├── ingestion/
│   ├── ingestor.py               # Main ingestion engine (entry for raw data processing)
│   ├── file_reader.py            # Reads CSV, JSON, Excel, Parquet, zip  files 
│   ├── zip_handler.py            # Extracts and processes ZIP files and read subsequent files
│   ├── utils.py                  # File validation logic (invalid prefixes/suffixes)
│
├── transform/
│   ├── transform.py              # Data cleaning, type casting, null handling, vendor specific handling 
|   ├── mapper.py		   # column mapping and find best suitable column
│	├── cleaner.py		  		   # handling missing values , data types and date handling │
|   ├── utils.py		   # logic to select best column bsed on most non-null values when column not given and extract date from filename when date column not mentioned
|   ├── validator.py		   # simple validation that total revenue and total unit should not be negative and future dates should remove. there is scope to improve validation.
|   ├── aggregator.py	           # this part of code aggregate df result using group by date,sku,data_source and calculates total revenue, and total units sold. there is still scope to improve
├── config.py                    # Schema mapping, column standardization rules, derive logic
│
├── output/
│   ├── blinkit_final_daily_sales.csv
│   ├── myntra_final_daily_sales.csv
│   ├── nykaa_online_final_daily_sales.csv
│   ├── zepto_final_daily_sales.csv
│
├── main.py                      # Pipeline execution entry point
├── README.md


---

# Supported File Formats

The pipeline supports multiple input formats:

### Supported files:

 CSV (.csv)
 Excel (.xlsx, .xls)
 JSON (.json)
 Parquet (.parquet)
 ZIP (.zip) → auto-extracted and processed

---

#  Core Modules Explanation

---

##  ingestion/ingestor.py

Main ingestion engine that reads vendor folders and loads raw data.

###  Responsibilities:

 Iterates vendor-wise folders
 Calls file_reader.py
 Handles folder traversal using os.walk
 Filters invalid files
 Combines multiple files into single DataFrame per vendor

---

##  ingestion/file_reader.py

Reads individual files dynamically.

###  Logic:

 Detects file type based on extension
 Reads:

   CSV → pandas.read_csv()
   Excel → pandas.read_excel()
   JSON → pandas.read_json()
   Parquet → pandas.read_parquet()
 If ZIP → passes to zip_handler.py

---

## ingestion/zip_handler.py

Handles compressed files.

###  Logic:

 Extracts ZIP contents
 Iterates internal files
 Sends each file back to file_reader.py
 Recursively processes nested files

---

##  ingestion/utils.py


File validation layer.

### Logic:

 Removes invalid files like:

   .DS_Store
   ._filename
   .tmp

 Ensures only valid data files are processed

---

##  transform/cleaner.py

Data cleaning & standardization layer.

###  Logic:

 Converts data types:

   date → datetime
   qty/revenue → numeric
 Handles missing values
 Removes invalid rows
 Standardizes date format (YYYY-MM-DD)
 Drops incomplete records (sku/date null)

---

##  config.py

###  Schema Mapping

Maps vendor columns --> standard schema:

"sku", "date", "total_units", "total_revenue"


### Derived Logic for some vendors like nykaa blinkit

Example:
total_revenue = selling_price * total_units


### Column Candidates

Used for flexible schema detection

###  Date Column Mapping

Handles vendor-specific date columns


---

##  main.py

Pipeline entry point.

### Flow:

ingestion → transformation → cleaning → aggregation → output


---

# Data Flow Summary

1. Read vendor folders
2. Load all files (CSV/JSON/Excel/Parquet/ZIP)
3. Validate files names prefixes suffixes
4. Standardize schema using config
5. Apply derived business logic (revenue calculation)
6. Clean and fix data types
7. Aggregate by (date, sku, source)
8. Save final output CSV


---

#  Output Schema

Final dataset contains:

| Column        | Description             |
| ------------- | ----------------------- |
| date          | date        |
| sku           | Product identifier      |
| total_units   | Total quantity sold     |
| total_revenue | Total revenue generated |
| data_source   | Vendor name             |

Scope of improvements:
1. more data cleaning for some vendors. blinkit and zepto
2. can develop Validation report that will validate generated output with source summary.

---

# Author

Rajesh Nimbalkar
Big data Engineer

