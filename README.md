# Personal Software Projects

A collection of personal software projects, practical applications, and programming experiments.

This repository showcases my interest in software development, problem-solving, and building applications that address real needs.

The projects cover different areas of programming, including web development, data processing, algorithms, and application design.

Most applications were originally developed for personal use or specific practical purposes. Some interfaces are in Polish.


## Project Index

| Project | Description | Technologies | Demo |
|---|---|---|---|
| [Ticket Price Calculator](ticket-price-calculator/) | Calculates individual railway ticket prices from a combined transaction amount and different discounts. | HTML, CSS, JavaScript | [Live Demo](https://przebisnieg.github.io/Personal-Software-Projects/ticket-price-calculator/index.html) | 
| [QR Code Detector](qr-code-detector/) | Experimental QR code detector developed in 2026 for Polish railway signage, using a custom-trained YOLO11 model and browser-based inference. | Python, YOLO11, ONNX, JavaScript | [Live Demo](https://qr-detection-web-app.netlify.app/) | 
| [Workday Time Tracker](workday-time-tracker/) | Personal workday timer with progress tracking, meeting management, work history, and customizable themes. | HTML, CSS, JavaScript | [Live Demo](https://przebisnieg.github.io/Personal-Software-Projects/workday-time-tracker/index.html) | 
| [Python Projects](python-mini-projects/) | Collection of small Python programs exploring algorithms, text processing, and file handling. | Python | [Source Code](python-projects/) |
| [Roblox Asset Uploader](roblox-asset-uploader/) | Python desktop application for bulk uploading PNG assets to Roblox, with resumable operations and export of asset identifiers. | Python, Tkinter, Roblox Open Cloud API | [Source Code](roblox-asset-uploader/) | 
| [Image Asset Extractor](image-asset-extractor/) | Python desktop tool for automatically detecting, cropping, and exporting individual graphics from composite images. | Python, OpenCV, NumPy, Pillow, Tkinter | [Source Code](image-asset-extractor/) |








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



### 2. QR Code Detector (2026)

An experimental computer vision application developed to detect QR codes on Polish railway station information boards and passenger information signs.

The project uses a custom-trained YOLO11 model and ONNX Runtime Web to analyze photographs directly in the browser.

The model was trained on a relatively small dataset specifically focused on railway signage. The repository also includes basic Python scripts demonstrating dataset preparation using OpenCV and YOLO11 model training.

**Key features:**
- Specialized QR code detection using YOLO11
- Batch image processing
- Bounding box visualization and confidence scores
- Adjustable detection threshold
- CSV, ZIP, and annotated image exports
- Local browser-based inference
- Responsive web interface
- Example Python training scripts and railway photographs

**Technologies:** Python, YOLO11, OpenCV, ONNX Runtime Web, HTML5, CSS3, JavaScript

**[Live Demo](https://qr-detection-web-app.netlify.app/)** | **[Source Code](qr-code-detector/)**


### 3. Workday Time Tracker (2026)

A personal web application designed to track working hours, monitor daily progress, and organize work-related activities.

The application combines a real-time timer, customizable working intervals, independent meeting tracking, and weekly or monthly work summaries.

**Key features:**
- Real-time elapsed and remaining work time calculations
- Visual daily progress tracking
- Interactive 30-minute and 60-minute work intervals
- Independent meeting tracking
- Weekly and monthly work history
- Local data persistence using browser storage
- Five customizable visual themes
- Responsive interface

**Technologies:** HTML5, CSS3, JavaScript, localStorage

**[Live Demo](https://przebisnieg.github.io/Personal-Software-Projects/workday-time-tracker/index.html)** | **[Source Code](workday-time-tracker/)**


### 4. Python Projects

A collection of smaller Python programming projects and exercises.

The collection currently includes:

1) Caesar cipher implementation supporting Polish characters, configurable character shifts, and file-based encryption.

**Key features:**
- Basic encryption algorithms
- Polish alphabet support
- String manipulation
- Reading and writing text files
- Configurable program parameters

2)


**Technologies:** Python

**[Source Code](python-mini-projects/)**


### 5. Roblox Asset Uploader (2026)

A Python desktop application designed to automate bulk image uploading to Roblox through the Open Cloud API.

The application includes a graphical interface, resumable upload operations, SHA-256-based duplicate detection, and automated export of asset identifiers.

**Key features:**
- Bulk PNG uploads and recursive folder scanning
- Roblox Open Cloud API integration
- Resumable uploads with saved operation states
- SHA-256-based duplicate upload prevention
- API error and rate-limit handling
- JSON, CSV, and Lua asset identifier exports
- Tkinter graphical interface

**Technologies:** Python, Tkinter, Requests, Roblox Open Cloud API

**[Source Code](roblox-asset-uploader/)**



### 6. Image Asset Extractor (2026)

A Python desktop application designed to automatically extract individual graphical elements from composite images, sprite sheets, and illustration collections.

The application uses OpenCV-based image processing to detect separate objects, remove simple backgrounds, and export individual graphics as transparent PNG files.

**Key features:**
- Automatic object detection using connected-component analysis
- Transparent and light-background processing
- Adjustable detection thresholds and object grouping
- Interactive bounding box visualization
- Manual correction of detected regions
- Individual transparent PNG exports
- Tkinter desktop interface
- Support for multiple image formats

**Technologies:** Python, OpenCV, NumPy, Pillow, Tkinter

**[Source Code](image-asset-extractor/)**

