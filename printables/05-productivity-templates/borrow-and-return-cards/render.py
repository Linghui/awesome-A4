import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).resolve().parents[3] / "scripts" / "render_low_data_sheet.py"), run_name="__main__")
