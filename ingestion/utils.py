from config import INVALID_PREFIXES, INVALID_SUFFIXES

def is_valid_file(file): # This function checks if a given file name is valid based on certain criteria defined in the config. It returns True if the file name does not start with any of the specified invalid prefixes and does not end with any of the specified invalid suffixes. Otherwise, it returns False, indicating that the file should be ignored during processing.
    return not ( # The function uses a combination of the startswith() and endswith() string methods to check the file name against the lists of invalid prefixes and suffixes. If the file name starts with any of the invalid prefixes or ends with any of the invalid suffixes, the function will return False, indicating that the file is not valid for processing. If the file name does not match any of these conditions, it will return True, allowing the file to be processed further in the data ingestion pipeline.
        file.startswith(INVALID_PREFIXES) or
        file.endswith(INVALID_SUFFIXES)
    )