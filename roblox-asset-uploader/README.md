# Roblox Asset Uploader (2026)

A desktop application developed to automate the process of uploading multiple image assets to Roblox using the Roblox Open Cloud API.

The application provides a graphical interface for managing bulk uploads, tracking progress, resuming interrupted operations, and exporting uploaded asset identifiers.

## Project Background

This project was created in 2026 to simplify the process of uploading large collections of PNG graphics to Roblox.

Manually uploading individual images can become repetitive and time-consuming, particularly when working with collections containing dozens or hundreds of assets.

The main goal was to automate this process while maintaining control over upload progress, handling API limitations, and avoiding unnecessary duplicate uploads.

## Features

- **Bulk image uploading** — upload multiple PNG files from a selected directory.
- **Recursive folder scanning** — automatically find images in subdirectories.
- **Roblox Open Cloud API integration** — upload images using authenticated API requests.
- **Graphical interface** — configure uploads using a Tkinter desktop application.
- **Upload progress logging** — display information about processed files and upload results.
- **Resumable operations** — continue interrupted uploads using saved operation states.
- **Duplicate upload prevention** — use SHA-256 hashes to identify unchanged files that have already been uploaded.
- **API rate-limit handling** — respond to HTTP 429 errors and pause or stop operations when necessary.
- **Error handling** — stop processing when an upload fails to prevent repeated errors.
- **Export functionality** — generate JSON, CSV, and Lua files containing uploaded asset identifiers.
- **Manual cancellation** — stop processing using the application's interface.

## Technologies

- Python 3
- Tkinter
- Requests
- Roblox Open Cloud API
- JSON and CSV
- SHA-256 hashing
- Python threading and queue modules

## How It Works

The application scans the selected directory for PNG images, including files stored in subdirectories.

Each image is uploaded to Roblox through the Open Cloud Assets API.

The program tracks the status of each upload and saves information about completed operations, allowing uploads to be resumed if interrupted.

File hashes are used to identify unchanged images and avoid uploading the same file again unnecessarily.

After processing, the application generates several files containing the uploaded assets and their Roblox identifiers.

## Generated Files

The application creates an `_roblox_export/` directory containing:

- **`state.json`** — stores upload states and information used to resume operations.
- **`assets.json`** — contains uploaded asset identifiers and their original relative file paths.
- **`assets.csv`** — provides the same asset information in CSV format.
- **`Assets.lua`** — generates a Lua module mapping image paths to Roblox asset identifiers.

The generated Lua module can be used in Roblox projects to reference uploaded images.

## Running the Project

### Requirements

- Python 3.9 or newer
- A Roblox account with access to the required Open Cloud API functionality
- A valid Roblox Open Cloud API key with appropriate permissions
- An internet connection

### Installation

1. Download or clone the repository.
2. Open the `roblox-asset-uploader` directory.
3. Install the required Python packages:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python upload.py
```

5. Select the directory containing PNG graphics.
6. Enter your Roblox User ID and Open Cloud API key.
7. Click **Prześlij / wznów** to start uploading.

The application displays upload progress and saves generated asset identifiers in the `_roblox_export/` directory.

## Security and Limitations

The application requires a valid Roblox Open Cloud API key to authenticate upload requests.

The API key is entered through the application interface and is not hardcoded in the source code.

**Important considerations:**

- API keys should never be committed to public repositories.
- Roblox API permissions, upload limits, and platform requirements may change.
- The application currently supports PNG image uploads.
- Interrupted operations can be resumed using saved state information, although API failures may still require manual intervention.
- Uploaded assets remain subject to Roblox moderation and platform restrictions.
- The application is intended as a personal automation utility rather than a production-ready asset management platform.

## Language

The application interface and progress messages are primarily in **Polish**.

Project documentation is provided in English.

## Project Status

**2026 — Personal automation project.**

The project demonstrates the use of REST APIs, authenticated HTTP requests, multithreading, file hashing, state persistence, and automated data export in a Python desktop application.

It was developed to simplify repetitive asset uploading tasks and provide a more convenient workflow for managing collections of Roblox images.

The application may require adjustments if the Roblox Open Cloud API changes.

This project was developed with the assistance of AI tools.
