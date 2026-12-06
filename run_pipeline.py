"""Re-runs the whole analysis end to end (cross-platform).

    python run_pipeline.py

Order: execute notebooks (cleaning -> EDA -> analysis -> combined) -> build PDF reports -> run tests.
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = ["notebooks/1_data_cleaning.ipynb", "notebooks/2_eda.ipynb", "notebooks/3_analysis.ipynb", "capstone_analysis.ipynb"]

def run(cmd):
    print("\n>>", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)

for nb in NOTEBOOKS:
    run([sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute", "--inplace", "--ExecutePreprocessor.timeout=600", nb])
run([sys.executable, "src/build_pdf_reports.py"])
run([sys.executable, "-m", "pytest", "-q"])
print("\nDone. Outputs: data/cleaned_data.csv, reports/, notebooks (with outputs).")
