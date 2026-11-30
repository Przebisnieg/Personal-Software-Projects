# Personal Software Projects

A collection of personal software projects, practical applications, and programming experiments.

This repository showcases my interest in software development, problem-solving, and building applications that address real needs.

The projects cover different areas of programming, including web development, data processing, algorithms, and application design.

Most applications were originally developed for personal use or specific practical purposes. Some interfaces are in Polish.


## Project Index

| Project | Description | Technologies | Demo |
|---|---|---|---|
| [Ticket Price Calculator](ticket-price-calculator/) | Calculates individual railway ticket prices from a combined transaction amount and different discounts. | HTML, CSS, JavaScript | [Live Demo](https://przebisnieg.github.io/Personal-Software-Projects/ticket-price-calculator/index.html) | 
| [QR Code Detector](qr-code-detector/) | Experimental QR code detection system trained on a small dataset of Polish railway signage photographs. | Python, YOLO11, ONNX, JavaScript | [Live Demo](https://qr-detection-web-app.netlify.app/) |




## Projects

### 1. Ticket Price Calculator

A web-based calculator developed to simplify the calculation of individual railway ticket prices when multiple tickets with different discounts are purchased together.

The application reconstructs the original base fare and individual discounted prices from the total transaction amount, helping railway staff perform calculations during ticket inspections.

**Key features:**
- Reverse calculation of the original base fare
- Support for multiple tickets and individual discounts
- Automatic price recalculation
- Dynamic addition and removal of tickets
- Individual ticket price breakdown

**Technologies:** HTML5, CSS3, JavaScript

**[Live Demo](https://przebisnieg.github.io/Personal-Software-Projects/ticket-price-calculator/index.html)** | **[Source Code](ticket-price-calculator/)**


### 2. QR Code Detector

An experimental computer vision application developed to detect QR codes on Polish railway station information boards and passenger information signs.

The project uses a custom-trained YOLO11 model and ONNX Runtime Web to analyze photographs directly in the browser.

The model was trained on a relatively small, specialized dataset. It performs detection in its intended railway environment but has limited generalization to other types of QR codes.

**Key features:**
- QR code detection using a custom-trained YOLO11 model
- Batch image processing
- Bounding box visualization and confidence scores
- Adjustable detection threshold
- CSV and ZIP result exports
- Local browser-based inference
- Responsive web interface

**Technologies:** Python, YOLO11, ONNX Runtime Web, HTML5, CSS3, JavaScript

**[Live Demo](https://qr-detection-web-app.netlify.app/)** | **[Source Code](qr-code-detector/)**
