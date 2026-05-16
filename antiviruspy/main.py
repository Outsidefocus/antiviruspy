#!/usr/bin/env python3
"""Main script: create test file, wait for AV, then clean up."""

import sys
import time
import os
from src.eicar import create_eicar_file
from src.tester import check_file_exists
from src.cleaner import cleanup


def main():
  print("=== Antivirus Test & Remove Tool ===\n")

  # Step 1: Create the EICAR test file
  test_file = create_eicar_file()
  print(f"[*] Created EICAR test file: {test_file}")
  print("[!] Your antivirus SHOULD detect and delete it within seconds.\n")

  # Step 2: Wait for antivirus to act
  print("Waiting 10 seconds for antivirus to respond...")
  time.sleep(10)

  # Step 3: Check if file still exists
  if check_file_exists(test_file):
    print("[⚠] Antivirus did NOT remove the file. It may not be active.")
    print("[*] Running manual cleanup...")
    cleanup(test_file)
  else:
    print("[✓] Antivirus successfully removed the test file.")

  # Final check
  if not os.path.exists(test_file):
    print("[✓] Test file is gone. All clean.")
  else:
    print("[!] Manual deletion may be required. Run the tool again or delete manually.")

  print("\nTest completed.")


if __name__ == "__main__":
  sys.exit(main())