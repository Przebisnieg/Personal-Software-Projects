
from pathlib import Path
import random
import shutil

import cv2
import numpy as np


# Source photographs
SOURCE = Path(
    r"C:\Users\karol\Desktop\Inny\Kody i programowanie"
    r"\Projekty kolej\Apka do qr kodów\zdjęcia kodów QR"
)

POSITIVE = SOURCE / "Kod"
NEGATIVE = SOURCE / "Brak kodu"

# Output directories
ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "dataset"
REVIEW = ROOT / "review"

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
detector = cv2.QRCodeDetector()


def read_image(path):
    # Supports Polish characters in Windows paths
    data = np.fromfile(str(path), dtype=np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)


def find_qr_codes(image):
    boxes = []

    # Try detecting multiple QR codes
    try:
        found, points = detector.detectMulti(image)
        if found and points is not None:
            boxes = list(points)
    except cv2.error:
        pass

    # Fallback to single-code detection
    if not boxes:
        found, points = detector.detect(image)
        if found and points is not None:
            boxes = [points]

    return boxes


def convert_box(points, width, height):
    points = np.asarray(points).reshape(-1, 2)

    x1 = max(0, float(points[:, 0].min()))
    y1 = max(0, float(points[:, 1].min()))
    x2 = min(width, float(points[:, 0].max()))
    y2 = min(height, float(points[:, 1].max()))

    cx = ((x1 + x2) / 2) / width
    cy = ((y1 + y2) / 2) / height
    w = (x2 - x1) / width
    h = (y2 - y1) / height

    if w <= 0 or h <= 0:
        return None

    return f"0 {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}"


def main():
    if not POSITIVE.is_dir() or not NEGATIVE.is_dir():
        raise FileNotFoundError(
            "Check the Kod and Brak kodu folder paths."
        )

    # Do not silently overwrite an existing dataset
    if DATASET.exists() or REVIEW.exists():
        raise FileExistsError(
            "dataset/ or review/ already exists. "
            "Move or rename the previous output first."
        )

    REVIEW.mkdir(parents=True)
    records = []
    missed = 0

    for folder, has_qr in [(POSITIVE, True), (NEGATIVE, False)]:
        for path in sorted(folder.rglob("*")):
            if path.suffix.lower() not in EXTENSIONS:
                continue

            image = read_image(path)
            if image is None:
                print("Cannot read:", path)
                continue

            height, width = image.shape[:2]

            if has_qr:
                points = find_qr_codes(image)
                labels = [
                    convert_box(p, width, height)
                    for p in points
                ]
                labels = [x for x in labels if x]

                if not labels:
                    missed += 1
                    target = REVIEW / f"missed_{missed:04d}{path.suffix}"
                    shutil.copy2(path, target)
                    print("Needs manual labeling:", path.name)
                    continue
            else:
                # Negative image: no target QR code
                labels = []

            records.append((path, labels, has_qr))

    random.Random(42).shuffle(records)

    # Split positive and negative images separately
    positives = [r for r in records if r[2]]
    negatives = [r for r in records if not r[2]]

    def split(items):
        if len(items) < 2:
            raise ValueError(
                "At least two images per category are required."
            )
        n = max(1, min(len(items) - 1, round(len(items) * 0.8)))
        return items[:n], items[n:]

    train_pos, val_pos = split(positives)
    train_neg, val_neg = split(negatives)

    for split_name, items in [
        ("train", train_pos + train_neg),
        ("val", val_pos + val_neg),
    ]:
        images_dir = DATASET / "images" / split_name
        labels_dir = DATASET / "labels" / split_name
        images_dir.mkdir(parents=True, exist_ok=True)
        labels_dir.mkdir(parents=True, exist_ok=True)

        for number, (path, labels, _) in enumerate(items, start=1):
            name = f"{split_name}_{number:05d}"
            shutil.copy2(
                path, images_dir / f"{name}{path.suffix.lower()}"
            )
            (labels_dir / f"{name}.txt").write_text(
                "\n".join(labels),
                encoding="utf-8"
            )

    yaml_content = (
        f"path: '{DATASET.as_posix()}'\n"
        "train: images/train\n"
        "val: images/val\n"
        "names:\n"
        "  0: qr_code\n"
    )

    (DATASET / "data.yaml").write_text(
        yaml_content, encoding="utf-8"
    )

    print("\nDataset created:", DATASET)
    print("Training images:", len(train_pos) + len(train_neg))
    print("Validation images:", len(val_pos) + len(val_neg))
    print("Positive images needing review:", missed)
    print("Review folder:", REVIEW)


if __name__ == "__main__":
    main()
