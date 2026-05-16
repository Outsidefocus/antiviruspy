"""Generate the EICAR test file."""
import os
import tempfile
import base64

# EICAR test string (base64 encoded to avoid casual AV interference)
EICAR_B64 = "WDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo="


def create_eicar_file(directory=None):
  """
  Write the EICAR string to a file in the specified directory.
  If no directory is given, uses system temp directory.
  Returns the full path to the created file.
  """
  if directory is None:
    directory = tempfile.gettempdir()

  test_file = os.path.join(directory, "eicar_test.txt")

  # Decode from base64 to the actual EICAR signature
  eicar_string = base64.b64decode(EICAR_B64).decode('ascii')

  with open(test_file, "w") as f:
    f.write(eicar_string)

  return test_file