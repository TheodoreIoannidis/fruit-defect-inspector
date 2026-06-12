from pathlib import Path
from PIL import Image
import pandas as pd

DATA_ROOT = Path("data/")
OUTPUT_PATH = Path("data/metadata/orange_fruit_manifest_raw.csv")

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def main():
    rows = []

    if not DATA_ROOT.exists():
        raise FileNotFoundError(f"Dataset path does not exist: {DATA_ROOT}")

    class_dirs = [p for p in DATA_ROOT.iterdir() if p.is_dir()]

    if not class_dirs:
        raise RuntimeError(f"No class folders found in {DATA_ROOT}")

    for class_dir in class_dirs:
        label = class_dir.name.lower().strip()

        for image_path in class_dir.rglob("*"):
            if image_path.suffix.lower() not in VALID_EXTENSIONS:
                continue

            try:
                with Image.open(image_path) as img:
                    width, height = img.size

                rows.append({
                    "image_path": str(image_path),
                    "label": label,
                    "width": width,
                    "height": height,
                    "is_valid": True,
                    "error": None,
                })

            except Exception as e:
                rows.append({
                    "image_path": str(image_path),
                    "label": label,
                    "width": None,
                    "height": None,
                    "is_valid": False,
                    "error": str(e),
                })

    df = pd.DataFrame(rows)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("Dataset summary")
    print("----------------")
    print(f"Total image files: {len(df)}")
    print(f"Valid images: {df['is_valid'].sum()}")
    print(f"Invalid images: {(~df['is_valid']).sum()}")

    print("\nClass distribution")
    print(df["label"].value_counts())

    print(f"\nSaved manifest to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()