"""Check if a file is still present on disk."""
import os

def check_file_exists(file_path):
    """Return True if the file exists, False otherwise."""
    return os.path.exists(file_path)