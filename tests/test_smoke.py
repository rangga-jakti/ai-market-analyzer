import py_compile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SmokeTests(unittest.TestCase):
    def test_project_files_exist(self):
        for name in ("manage.py", "README.md", "requirements.txt"):
            self.assertTrue((ROOT / name).is_file(), name)

    def test_entrypoint_compiles(self):
        py_compile.compile(str(ROOT / "manage.py"), doraise=True)


if __name__ == "__main__":
    unittest.main()
