"""Manually delete the test file if antivirus didn't remove it."""
import os

def cleanup(file_path):
    """Delete the given file if it exists."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"[*] Manually deleted: {file_path}")
        else:
            print("[*] File already gone. No cleanup needed.")
    except Exception as e:
        print(f"[!] Could not delete {file_path}: {e}")