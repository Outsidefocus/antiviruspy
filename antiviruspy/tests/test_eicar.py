import unittest
import os
import tempfile
from src.eicar import create_eicar_file

class TestEicar(unittest.TestCase):
    def test_creates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = create_eicar_file(tmpdir)
            self.assertTrue(os.path.exists(path))
            with open(path, "r") as f:
                content = f.read()
            self.assertIn("X5O!P%@AP", content)  # EICAR starts with this

if __name__ == "__main__":
    unittest.main()