"""
setup_project.py — One-time setup script.

Run this ONCE after cloning the repo to create all required folders.
Usage:
    python setup_project.py
"""

import sys
from pathlib import Path

# Add project root to path so we can import config
PROJECT_ROOT = Path(__file__).parent.resolve()
sys.path.insert(0, str(PROJECT_ROOT))

import config as cfg

FOLDERS_TO_CREATE = [
    cfg.RAW_DATASET,
    cfg.PROCESSED_DATASET,
    cfg.MODELS_DIR,
    cfg.LOGS_DIR,
    cfg.PLOTS_DIR,
    cfg.PREDICTIONS_DIR,
]

def setup():
    print("=" * 60)
    print("  Fruit Disease Detection — Project Setup")
    print("=" * 60)

    all_ok = True
    for folder in FOLDERS_TO_CREATE:
        folder.mkdir(parents=True, exist_ok=True)
        # Re-check after mkdir
        if folder.exists():
            print(f"  [OK]   : {folder.relative_to(PROJECT_ROOT)}")
        else:
            print(f"  [FAIL] : {folder.relative_to(PROJECT_ROOT)}")
            all_ok = False

    print()
    if all_ok:
        print("  [SUCCESS] All folders ready!")
        print()
        print("  Next steps:")
        print(f"  1. Place your raw dataset in:  {cfg.RAW_DATASET}")
        print( "     Expected structure:")
        print( "       dataset/raw/APPLE/Blotch_Apple/  <- images here")
        print( "       dataset/raw/APPLE/Healthy_Apple/ <- images here")
        print( "       dataset/raw/GUAVA/...")
        print( "       dataset/raw/MANGO/...")
        print( "       dataset/raw/POMEGRANATE/...")
        print()
        print( "  2. Run notebooks in order:")
        print( "       01_dataset_analysis.ipynb")
        print( "       02_data_preprocessing.ipynb")
        print( "       03_model_building.ipynb")
        print( "       04_model_training.ipynb")
        print( "       05_evaluation.ipynb")
    else:
        print("  [ERROR] Some folders could not be created. Check permissions.")

if __name__ == "__main__":
    setup()
