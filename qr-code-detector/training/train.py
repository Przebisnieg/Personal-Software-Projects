
from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent

DATA = ROOT / "dataset" / "data.yaml"
OUTPUT = ROOT / "runs"


def main():
    if not DATA.exists():
        raise FileNotFoundError(
            "Missing dataset/data.yaml. "
            "Prepare and verify the dataset first."
        )

    model = YOLO("yolo11n.pt")

    model.train(
        data=str(DATA),
        epochs=100,
        imgsz=960,
        batch=4,
        patience=20,
        project=str(OUTPUT),
        name="qr_detector",
        seed=42,
        workers=0,
        plots=True,
    )

    best_model_path = (
        OUTPUT / "qr_detector" / "weights" / "best.pt"
    )

    print("Training completed.")
    print("Best model:", best_model_path)


if __name__ == "__main__":
    main()
