import zipfile # The zipfile module is imported to handle zip files. It provides tools to create, read, write, append, and list a ZIP file. In this context, it will be used to extract the contents of zip files that are encountered during the data ingestion process. The handle_zip function will utilize this module to read and process the files contained within the zip archive, allowing us to integrate zip file handling seamlessly into our data ingestion pipeline.
import os # The os module is imported to interact with the operating system. It provides a way of using operating system dependent functionality like reading or writing to the file system, navigating directories, and handling file paths. In this context, it will be used to traverse through directories, construct file paths, and manage extracted files from zip archives during the data ingestion process. The os.walk() function will be particularly useful for recursively traversing directories and processing files while ignoring certain directories based on our validation rules.
import shutil # The shutil module is imported to perform high-level file operations. It provides functions for copying and removing files and directories. In this context, it will be used to manage the temporary directories created when extracting zip files. Specifically, if a directory already exists for extracted contents, shutil.rmtree() will be used to remove it before extracting new contents from the zip file. This ensures that we have a clean workspace for each zip file we process, preventing potential conflicts or errors from leftover files from previous extractions.

def handle_zip(zip_path, read_file_func, is_valid_file):

    extracted_dfs = []
    extract_dir = zip_path + "_extracted"

    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

    for root, dirs, files in os.walk(extract_dir):

        dirs[:] = [d for d in dirs if not d.startswith('__MACOSX')]

        for file in files:

            if not is_valid_file(file):
                continue

            file_path = os.path.join(root, file)

            df = read_file_func(file_path)

            if df is not None and not df.empty:
                extracted_dfs.append(df)

    if extracted_dfs:
        import pandas as pd
        return pd.concat(extracted_dfs, ignore_index=True)

    return None