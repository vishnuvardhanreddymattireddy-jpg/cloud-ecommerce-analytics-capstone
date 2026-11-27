from pathlib import Path
import runpy
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "_project_source"
if not (SOURCE / "app.py").exists():
    with ZipFile(ROOT / "project_source.zip") as archive:
        archive.extractall(SOURCE)
sys.path.insert(0, str(SOURCE))
runpy.run_path(str(SOURCE / "app.py"), run_name="__main__")
