# QR Code Detector (2026)

## Live Demo

[Open the QR Code Detector](https://qr-detection-web-app.netlify.app/)

An experimental computer vision application developed to detect QR codes on Polish railway station information boards and passenger information signs.

The application uses a custom-trained YOLO11 object detection model to locate QR codes in photographs and display their positions using bounding boxes and confidence scores.

It supports batch image analysis and processes photographs locally in the user's browser.

## Project Background

This project was created in 2026 as an experiment in computer vision and machine learning, focusing on QR codes found on Polish railway infrastructure.

The original goal was to identify small QR codes placed on station information signs, timetable displays, and passenger information boards, often photographed from a distance.

The model was trained using a relatively small, specialized collection of railway-related photographs. It was designed specifically for this environment rather than for general-purpose QR code detection.

The trained model was exported to ONNX and integrated into a browser-based application, allowing users to test the detection system without running Python locally.

## Features

- **QR code detection** — locate QR codes using a custom-trained YOLO11 model.
- **Batch image processing** — upload and analyze multiple photographs in one session.
- **Bounding box visualization** — highlight detected QR codes in the original images.
- **Confidence scores** — display confidence scores for individual detections.
- **Adjustable confidence threshold** — filter detections without repeating model inference.
- **Result filtering** — display photographs with detected QR codes, without detections, or with processing errors.
- **Image export** — download photographs with detection annotations.
- **CSV export** — export detection results, confidence scores, and coordinates.
- **ZIP export** — download multiple annotated photographs together.
- **Local image processing** — run inference directly in the browser using ONNX Runtime Web.
- **Responsive interface** — support desktop and mobile screen sizes.

## Technologies

- Python
- YOLO11 (Ultralytics)
- OpenCV
- ONNX
- ONNX Runtime Web
- HTML5
- CSS3
- JavaScript (Vanilla JS)
- JSZip

## Model Training and Limitations

The model was trained on a small, specialized dataset consisting primarily of photographs of Polish railway infrastructure.

The training data focused on QR codes found on station information signs and related passenger information materials.

The model was intentionally designed for this particular use case. Its limited performance on other types of QR codes reflects the specialized training data and does not necessarily indicate a problem with the application itself.

**Known limitations:**

- Limited training dataset size and visual diversity.
- Reduced detection reliability on QR codes outside the intended railway environment.
- Possible missed detections, including QR codes within railway photographs.
- Detection performance may vary depending on image quality, object size, lighting, and viewing angle.
- No comprehensive evaluation against a large, independent benchmark dataset has been performed.

The application is intended as an experimental demonstration of a specialized object detection model, not as a universal or production-ready QR code detector.

It detects the **location of QR codes**, but does not decode their contents.

## Training Scripts

The `training/` directory contains basic Python scripts demonstrating how a QR code detection model can be trained using Ultralytics YOLO11.

- **`prepare_dataset.py`** — prepares a YOLO-compatible dataset, using OpenCV to automatically detect QR codes and generate initial bounding box annotations. Images that cannot be annotated automatically are separated for manual review.
- **`train.py`** — provides a basic YOLO11n training configuration, including 100 training epochs, a batch size of 4, and an input image size of 960 pixels.

The scripts demonstrate a basic training workflow and are provided for experimentation and further development.

**Important considerations:**

- The dataset preparation script contains local Windows file paths that must be adjusted before running it on another computer.
- Automatically generated annotations may be incomplete or inaccurate and should be manually verified.
- A larger and more representative collection of railway photographs would be beneficial for further model development.
- Training parameters, including the number of epochs, batch size, learning rate, and image resolution, could be evaluated and optimized.
- A separate, properly labeled test dataset would be necessary to measure detection accuracy reliably.

The current training scripts are examples of the model development process and are not intended to provide a fully automated, production-ready training pipeline.

## Example Images

The `pictures/` directory contains sample photographs illustrating the intended use case of the QR code detection model.

The images are divided into two categories:

- **`pictures/code/`** — railway photographs containing the target QR codes.
- **`pictures/no-code/`** — photographs without the target QR codes.

These images can be downloaded and uploaded to the [Live Demo](https://qr-detection-web-app.netlify.app/) to test the application's detection capabilities.

Detection results may vary depending on image quality and the selected confidence threshold.

## Language

The application interface is in **Polish**, as the project was originally developed for use with Polish railway-related photographs.

Project documentation is provided in English.

## Running the Project

1. Download or clone the repository.
2. Open the `qr-code-detector` directory.
3. Make sure the ONNX model is located at `models/best.onnx`.
4. Start a local HTTP server in the project directory.
5. Open the application in a modern web browser.
6. Upload photographs and run the detection process.

For example, using Python:

```bash
python -m http.server 8000
```

Open `http://localhost:8000` in your browser.

The application should be served through HTTP rather than opened directly using `file://`, as browser security restrictions may prevent the model from loading.

An internet connection is required to load external JavaScript libraries.

No backend is required for inference.

## Project Status

**2026 — Experimental personal project.**

The project demonstrates the development of a specialized QR code detection model using YOLO11, its export to ONNX, and its integration into a responsive web application.

The application was designed specifically for detecting QR codes on Polish railway information signs and station infrastructure.

The current model was trained using a small, specialized dataset. While it demonstrates the intended functionality, further development would benefit from more training photographs, manually verified annotations, parameter optimization, and systematic evaluation.

The repository contains the browser application, exported ONNX model, example railway photographs, and basic Python training scripts.

This project was developed with the assistance of AI tools.
