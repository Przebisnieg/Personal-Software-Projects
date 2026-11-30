# QR Code Detector (2026)

## Live Demo

[Open the QR Code Detector](https://qr-detection-web-app.netlify.app/)

An experimental computer vision application developed to detect QR codes on Polish railway station information boards and passenger information signs.

The application uses a custom-trained YOLO11 object detection model to locate QR codes in photographs and display their positions using bounding boxes and confidence scores.

It supports analyzing multiple photographs and processing images locally in the browser.

## Project Background

This project was created in 2026 as an experiment in computer vision and machine learning, with a specific focus on detecting QR codes placed on railway station infrastructure.

The original goal was to identify small QR codes appearing on information signs, timetable displays, and passenger information boards, often photographed from a distance.

The model was trained using a relatively small collection of railway-related photographs, rather than a large and diverse general-purpose QR code dataset.

The trained model was exported to ONNX and integrated into a browser-based application, allowing users to test the detection system without running Python locally.

## Features

- **QR code detection** — locate QR codes using a custom-trained YOLO11 model.
- **Batch image processing** — upload and analyze multiple photographs in one session.
- **Bounding box visualization** — highlight detected QR codes in the original images.
- **Confidence scores** — display the model's confidence for each detection.
- **Adjustable confidence threshold** — filter detections without repeating model inference.
- **Result filtering** — display photographs with detected QR codes, without detections, or with processing errors.
- **Image export** — download photographs with detection annotations.
- **CSV export** — export detection results, confidence scores, and coordinates.
- **ZIP export** — download multiple annotated photographs together.
- **Local image processing** — run inference directly in the browser using ONNX Runtime Web.
- **Responsive interface** — support desktop and mobile devices.

## Technologies

- Python
- YOLO11 (Ultralytics)
- ONNX
- ONNX Runtime Web
- HTML5
- CSS3
- JavaScript (Vanilla JS)
- JSZip

## Model Training and Limitations

The model was trained on a small, specialized dataset consisting primarily of photographs of Polish railway infrastructure.

The training data focused on QR codes found on railway information signs and related passenger information materials.

As a result, the model is specialized for this particular visual environment and does not reliably detect every type of QR code.

**Known limitations:**

- Limited training dataset size and visual diversity.
- Reduced detection reliability on QR codes outside the original railway environment.
- Possible missed detections in photographs containing unfamiliar QR code designs or backgrounds.
- Detection performance may vary depending on image quality, object size, and lighting.
- No comprehensive evaluation against a large, independent benchmark dataset has been performed.

The application is intended as an experimental demonstration of a specialized object detection model, not as a universal or production-ready QR code detector.

It detects the **location of QR codes**, but does not decode their contents.


## Example Images

The `pictures/` directory contains sample photographs used to demonstrate the intended use case of the QR code detection model.

The images are divided into two categories:

- **`pictures/code/`** — railway photographs containing QR codes.
- **`pictures/no-code/`** — photographs without the target QR codes.

These images can be downloaded and uploaded to the [Live Demo](https://qr-detection-web-app.netlify.app/) to test the application's detection capabilities.

The model was trained on a small dataset focused on specific QR code signage found at Polish railway stations. Its performance is limited outside this environment, and some codes may remain undetected.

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

The project demonstrates the process of training a specialized object detection model, exporting it to ONNX, and integrating it into a responsive web application.

The application is functional within its intended use case but has known limitations due to the size and specialization of the training dataset.

Possible future improvements include expanding the training dataset, evaluating detection accuracy on a larger test set, and improving generalization to different types of QR codes.

This project was created with AI tools.
