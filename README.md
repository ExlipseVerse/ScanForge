# ScanForge

ScanForge is a lightweight desktop document-scanning and image-enhancement application built with **Python, PySide6, and OpenCV**.

The project is inspired by document-scanning features found in applications such as Google Drive. The goal is to turn ordinary document photos into cleaner, more scan-like images while providing simple controls for adjusting the result.

## Features

- Upload images from your computer
- Preview the selected image
- Document-style image enhancement
- Convert an ordinary document photo into a cleaner black-and-white document appearance
- Adjust image brightness
- Remove/reset the selected image
- PySide6 desktop interface
- OpenCV-based image processing

## Current Functionality

The current version focuses on the basic document-enhancement workflow.

A user can:

1. Upload an image.
2. Preview the image inside ScanForge.
3. Apply the document enhancement.
4. Adjust the brightness.
5. Preview the processed result.

The enhancement is designed to make ordinary document photographs look more like scanned documents, particularly by improving the background and text appearance.

## Planned Features

ScanForge is still being developed. Additional scanning and editing tools will be added over time.

Planned improvements include:

- Additional document filters
- More image enhancement modes
- Contrast adjustment
- Sharpening
- Noise reduction
- Shadow reduction
- Crop
- Rotate
- Manual document boundary adjustment
- Perspective correction
- PDF export
- Multi-page document scanning
- Better document detection
- Additional image controls

## Tech Stack

- **Python** — Application logic
- **PySide6** — Desktop GUI
- **OpenCV** — Image processing
- **NumPy** — Numerical and image operations

## Project Structure

```text
ScanForge/
│
├── main.py
│
├── scanner/
│   ├── __init__.py
│   └── scan.py
│
├── ui/
│   └── app.py
|   └── pages/
|        └── edit.py
|        └── home.py
│
├── output/
│
├── requirements.txt
├── .gitignore
└── README.md
