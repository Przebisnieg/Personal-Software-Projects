# Image Asset Extractor (2026)

A Python desktop application designed to automatically detect, separate, and export individual graphical elements from a larger image.

The application combines image processing techniques with an interactive graphical interface, allowing users to extract multiple objects from a single image and save them as separate PNG files with transparent backgrounds.

## Project Background

This project was created in 2026 to simplify the process of extracting individual graphical elements from composite images, sprite sheets, illustration collections, and other images containing multiple separate objects.

Manually cropping dozens of individual elements can be repetitive and time-consuming, particularly when each object needs to be saved as a separate image.

The main goal was to automate object detection and cropping while allowing users to correct the results manually when necessary.

The tool is designed for general image processing and is not limited to any particular type of graphics or application.

## Features

- **Automatic object detection** — identify separate graphical elements using image processing and connected-component analysis.
- **Background processing** — support transparent backgrounds and light-colored backgrounds.
- **Automatic cropping** — extract detected elements and remove unnecessary transparent margins.
- **Transparent PNG export** — save individual objects as separate PNG files with transparency.
- **Interactive selection editor** — display detected objects using numbered bounding boxes.
- **Manual corrections** — add missing selections or remove incorrect ones using mouse controls.
- **Adjustable detection settings** — configure the transparency threshold, pixel merging distance, and minimum object area.
- **Multiple image formats** — open PNG, JPG, JPEG, WEBP, and BMP images.
- **Batch object export** — export multiple detected objects from a single source image.
- **Graphical interface** — manage the extraction process through a Tkinter desktop application.

## Technologies

- Python 3
- OpenCV
- NumPy
- Pillow (PIL)
- Tkinter

## How It Works

The application processes a selected image using a combination of transparency analysis, background filtering, and connected-component detection.

### 1. Image Preparation

The source image is converted to RGBA format.

Depending on the selected processing mode, the application either uses the existing alpha channel or attempts to remove a light-colored background.

The automatic mode selects a processing method based on the image's transparency.

### 2. Object Detection

The processed image is analyzed using OpenCV's connected-component detection.

Nearby pixels can be merged to improve detection of objects consisting of multiple disconnected parts.

Objects smaller than the configured minimum area are ignored.

### 3. Manual Adjustments

Detected objects are displayed as numbered bounding boxes.

Users can adjust the results using the mouse:

- **Left mouse button:** draw a new selection rectangle.
- **Right mouse button:** remove an existing selection.
- **Detect Again:** reset the selections and repeat automatic detection using the current settings.

### 4. Export

Each selected element is cropped to its bounding box, with transparent margins removed where possible.

The extracted objects are saved as individual PNG files with a small amount of transparent padding.

Files are automatically named using the following convention:

`asset_001.png`, `asset_002.png`, `asset_003.png`, etc.

## Running the Project

### Requirements

- Python 3
- A desktop environment supporting Tkinter

### Installation

1. Download or clone the repository.
2. Open the `image-asset-extractor` directory.
3. Install the required Python packages:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python asset_extractor.py
```

### Usage

1. Click **Otwórz grafikę** to select an image.
2. Choose the processing mode: `auto`, `alpha`, or `white`.
3. Adjust the detection parameters if necessary.
4. Click **Wykryj ponownie** to repeat the detection.
5. Add or remove selection rectangles using the mouse.
6. Click **Eksport PNG** and select an output directory.

The extracted graphics are saved in a subfolder named after the original image.

## Detection Parameters

| Parameter | Description |
|---|---|
| Threshold | Controls the minimum alpha value used during image processing. |
| Pixel merging | Controls how closely separated image regions are grouped together. |
| Minimum area | Filters out detected regions smaller than the specified area. |
| Processing mode | Selects automatic, alpha-based, or light-background processing. |

Adjusting these parameters can improve the results depending on the source image.

## Limitations

The application uses traditional image processing rather than machine learning or semantic object recognition.

As a result, detection quality depends on the structure and background of the source image.

**Current limitations:**

- Objects touching or overlapping one another may be detected as a single element.
- Complex or textured backgrounds may interfere with automatic detection.
- Light-background processing may remove very light parts of an object.
- Objects containing disconnected components may require manual corrections or adjusted merging settings.
- Manual selections use rectangular bounding boxes rather than freehand outlines.

The application is best suited for images containing visually separated objects on transparent or relatively simple backgrounds.

## Language

The application interface is in **Polish**.

Project documentation is provided in English.

## Project Status

**2026 — Personal image processing and automation project.**

The project demonstrates practical applications of image segmentation, connected-component analysis, alpha-channel processing, automated file generation, and interactive desktop interfaces.

It was developed to reduce repetitive manual image extraction work while retaining the ability to review and correct automatic detection results.

Possible future improvements include more advanced background removal, interactive zooming, and additional object selection tools.

This project was developed with the assistance of AI tools.
