"""
organize_dataset.py

Reads from:  SUMMER_PROJECT/Processed_traning_data/<ClassName-timestamp>/<ClassName>/images...
Writes to:   SUMMER_PROJECT/dataset/raw/<FRUIT>/<ClassName>/images...

Fruit mapping (derived from class name suffix):
  _Apple       -> APPLE
  _Guava       -> GUAVA
  _Mango       -> MANGO
  _Pomegranate -> POMEGRANATE
"""

import shutil
import sys
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────────
PROJECT_ROOT   = Path(__file__).parent.resolve()
SOURCE_DIR     = PROJECT_ROOT / "Processed_traning_data"
DEST_RAW       = PROJECT_ROOT / "dataset" / "raw"

# ── Fruit mapping ──────────────────────────────────────────────────────────────
FRUIT_MAP = {
    "_Apple":       "APPLE",
    "_Guava":       "GUAVA",
    "_Mango":       "MANGO",
    "_Pomegranate": "POMEGRANATE",
}

def get_fruit(class_name: str) -> str:
    for suffix, fruit in FRUIT_MAP.items():
        if class_name.endswith(suffix):
            return fruit
    return "UNKNOWN"

def main():
    print("=" * 65)
    print("  Dataset Organizer")
    print("=" * 65)
    print(f"  Source : {SOURCE_DIR}")
    print(f"  Dest   : {DEST_RAW}")
    print()

    if not SOURCE_DIR.exists():
        print(f"[ERROR] Source folder not found: {SOURCE_DIR}")
        sys.exit(1)

    total_images  = 0
    total_classes = 0
    summary       = []

    # Each top-level folder looks like: Blotch_Apple-20260715T162230Z-1-001
    for outer_folder in sorted(SOURCE_DIR.iterdir()):
        if not outer_folder.is_dir():
            continue

        # Strip timestamp suffix to find the actual class name
        # Pattern: <ClassName>-<timestamp>-<part>-<seq>
        # Class name is everything before the first '-' followed by a date pattern
        folder_name = outer_folder.name

        # Find the inner subfolder which has the real class name
        inner_folders = [f for f in outer_folder.iterdir() if f.is_dir()]

        if not inner_folders:
            print(f"  [SKIP] No inner folder in: {folder_name}")
            continue

        # The inner folder IS the class name (e.g. Blotch_Apple)
        class_folder = inner_folders[0]
        class_name   = class_folder.name

        # Determine which fruit this class belongs to
        fruit = get_fruit(class_name)

        # Build destination path
        dest_class_dir = DEST_RAW / fruit / class_name
        dest_class_dir.mkdir(parents=True, exist_ok=True)

        # Count and copy all image files
        images = list(class_folder.rglob("*"))
        images = [f for f in images if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}]

        copied = 0
        for img_path in images:
            dest_file = dest_class_dir / img_path.name
            # Avoid overwriting if already exists (re-run safe)
            if not dest_file.exists():
                shutil.copy2(img_path, dest_file)
            copied += 1

        total_images  += copied
        total_classes += 1
        summary.append((fruit, class_name, copied))
        print(f"  [{fruit:<12}] {class_name:<50} {copied:>5} images")

    print()
    print("=" * 65)
    print("  Done! Summary by fruit:")
    print("=" * 65)

    from collections import defaultdict
    by_fruit = defaultdict(list)
    for fruit, cls, count in summary:
        by_fruit[fruit].append((cls, count))

    for fruit in sorted(by_fruit):
        fruit_total = sum(c for _, c in by_fruit[fruit])
        print(f"\n  {fruit} ({fruit_total} images):")
        for cls, count in sorted(by_fruit[fruit]):
            print(f"    {cls:<50} {count:>5}")

    print()
    print(f"  Total classes : {total_classes}")
    print(f"  Total images  : {total_images:,}")
    print()
    print(f"  Organized into: {DEST_RAW}")

if __name__ == "__main__":
    main()
