# ScanForge

ScanForge is a desktop document scanning and image enhancement application built with **Python, PySide6, and OpenCV**.

It is inspired by document-scanning tools such as Google Drive's scanner, allowing users to import an image of a document, process it, and apply scanning-oriented enhancements.

## Features

- Import images from the local filesystem
- Document detection and perspective correction
- Preview processed documents
- Image enhancement
- Brightness adjustment
- Basic document-oriented image processing
- Remove/reset the selected image
- PySide6 desktop interface
- OpenCV-powered image processing

## Tech Stack

- **Python** — Application logic
- **PySide6** — Desktop GUI
- **OpenCV** — Computer vision and image processing
- **NumPy** — Image and numerical operations

## How It Works

The basic scanning pipeline is:

```text
Input Image
     ↓
Image Preprocessing
     ↓
Edge Detection
     ↓
Contour Detection
     ↓
Document Detection
     ↓
Perspective Correction
     ↓
Image Enhancement
     ↓
Processed Document