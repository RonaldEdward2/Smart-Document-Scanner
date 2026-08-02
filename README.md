# Smart Document Scanner

## Project Overview

Smart Document Scanner is a computer vision application developed to automatically detect, scan, and extract textual information from business cards or rectangular documents.

The project combines traditional image processing techniques with Optical Character Recognition (OCR) to simulate the functionality of a portable document scanner. Instead of relying on deep learning-based object detection, the system uses OpenCV-based contour analysis and perspective transformation to identify the document boundary and generate a top-down scanned image.

Once the document has been rectified, the scanned image is enhanced using Contrast Limited Adaptive Histogram Equalization (CLAHE) and noise reduction before being processed by EasyOCR. The recognized text is then analyzed and exported into a structured JSON format for further processing.

The application supports both single-image and batch processing through a Command Line Interface (CLI). Docker support is also provided to ensure reproducible execution across different operating systems without requiring manual dependency installation.

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [System Architecture](#system-architecture)
- [Processing Pipeline](#processing-pipeline)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Batch Processing](#batch-processing)
- [Docker Usage](#docker-usage)
- [Output Structure](#output-structure)
- [Algorithm Explanation](#algorithm-explanation)
- [OCR Approach](#ocr-approach)
- [Preprocessing Decisions](#preprocessing-decisions)
- [Example Result](#example-result)
- [Performance Summary](#performance-summary)
- [Scenario Testing](#scenario-testing)
- [Assumptions](#assumptions)
- [Trade-offs](#trade-offs)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)

## Features

- Automatic business card detection
- Perspective correction using four-point transformation
- Image preprocessing for OCR optimization
- Contrast enhancement using CLAHE
- Optical Character Recognition (OCR) using EasyOCR
- Structured information extraction
- JSON export
- Batch image processing
- Command Line Interface (CLI)
- Docker support

## Project Structure

```
Smart-Document-Scanner/
│
├── dataset/                     # Sample input images
├── outputs/                     # Generated outputs
│   ├── debug/
│   ├── document_detection/
│   ├── enhancement/
│   ├── json/
│   ├── ocr/
│   └── perspective/
│
├── scanner/
│   ├── batch_processor.py
│   ├── biggest_contour.py
│   ├── contour_detector.py
│   ├── edge_detector.py
│   ├── enhancement.py
│   ├── image_loader.py
│   ├── information_extractor.py
│   ├── json_writer.py
│   ├── ocr.py
│   ├── perspective_transform.py
│   └── preprocessing.py
│
├── tests/                      # Testing scripts
│
├── app.py
├── Dockerfile
├── requirements.txt
├── README.md
├── .dockerignore
└── .gitignore
```

## Technologies Used

| Technology | Purpose                                 |
| ---------- | --------------------------------------- |
| Python 3   | Main programming language               |
| OpenCV     | Image processing and document detection |
| NumPy      | Numerical computation                   |
| EasyOCR    | Optical Character Recognition           |
| Docker     | Application containerization            |

## System Architecture

The Smart Document Scanner is designed using a modular architecture where each processing stage is implemented as an independent module. This design improves code readability, maintainability, and scalability.

```
                +----------------+
                |  Input Image   |
                +--------+-------+
                         |
                         v
               +------------------+
               | Image Loader     |
               +--------+---------+
                        |
                        v
               +------------------+
               | Preprocessing    |
               | - Grayscale      |
               | - Gaussian Blur  |
               +--------+---------+
                        |
                        v
               +------------------+
               | Edge Detection   |
               +--------+---------+
                        |
                        v
               +------------------+
               | Morphological    |
               | Operations       |
               +--------+---------+
                        |
                        v
               +------------------+
               | Contour Detection|
               +--------+---------+
                        |
                        v
               +------------------+
               | Perspective      |
               | Transformation   |
               +--------+---------+
                        |
                        v
               +------------------+
               | Enhancement      |
               | (CLAHE + Denoise)|
               +--------+---------+
                        |
                        v
               +------------------+
               | EasyOCR          |
               +--------+---------+
                        |
                        v
               +------------------+
               | Information      |
               | Extraction       |
               +--------+---------+
                        |
                        v
               +------------------+
               | JSON Output      |
               +------------------+
```

---

## Processing Pipeline

The document scanning pipeline consists of the following stages:

1. Load the input image.
2. Convert the image into grayscale.
3. Apply Gaussian Blur to reduce image noise.
4. Detect document edges using the Canny Edge Detector.
5. Apply dilation and morphological closing to strengthen document boundaries.
6. Detect all contours in the image.
7. Identify the largest rectangular contour as the document.
8. Perform perspective transformation to obtain a top-down document view.
9. Enhance the scanned image using CLAHE and noise reduction.
10. Extract text using EasyOCR.
11. Extract structured information from OCR results.
12. Save OCR results and structured information into JSON format.

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Smart-Document-Scanner
```

### Python Environment

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

### Docker

Build Docker image.

```bash
docker build -t smart-document-scanner .
```

---

## Usage

### Run with Python

```bash
python app.py --input dataset
```

---

### Run with Docker

```bash
docker run --rm ^
-v %cd%\dataset:/app/dataset ^
-v %cd%\outputs:/app/outputs ^
smart-document-scanner ^
--input dataset
```

---

## Output Structure

After processing, the application automatically generates the following folders.

```
outputs/

├── debug/
│     grayscale image
│     blurred image
│     edge image
│     dilated image
│     closed image
│
├── document_detection/
│     detected document
│
├── perspective/
│     perspective corrected image
│
├── enhancement/
│     enhanced document
│
├── ocr/
│     OCR text (.txt)
│
└── json/
      extracted information (.json)
```

---

## Algorithm Explanation

The application uses a traditional computer vision pipeline instead of deep learning-based document detection.

The major algorithm consists of:

- Grayscale conversion
- Gaussian Blur
- Canny Edge Detection
- Morphological Closing
- Contour Detection
- Largest Quadrilateral Selection
- Perspective Transformation
- CLAHE Enhancement
- EasyOCR
- Structured Information Extraction

The largest four-point contour is assumed to represent the business card or document.

---

## OCR Approach

OCR is performed using EasyOCR.

Before OCR, the document image is enhanced by:

- Grayscale conversion
- Contrast enhancement using CLAHE
- Non-local Means Denoising

The OCR engine returns:

- detected text
- confidence score
- bounding box coordinates

The extracted text is then parsed into structured information before being exported as JSON.

---

## Preprocessing Decisions

Several preprocessing techniques are applied before OCR.

| Technique             | Purpose                       |
| --------------------- | ----------------------------- |
| Grayscale             | Simplify image representation |
| Gaussian Blur         | Reduce image noise            |
| Canny Edge Detection  | Detect document boundary      |
| Dilation              | Strengthen detected edges     |
| Morphological Closing | Fill small gaps between edges |
| CLAHE                 | Improve local contrast        |
| Denoising             | Improve OCR accuracy          |

These preprocessing stages significantly improve OCR performance under different lighting conditions.

---

## Example Result

The following example demonstrates the complete processing pipeline of the Smart Document Scanner using a sample business card.

---

### 1. Original Image

The original input image containing the business card.

<p align="center">
  <img src="dataset/card1.jpeg" width="450">
</p>

---

### 2. Document Detection

The system detects the largest rectangular contour corresponding to the business card.

<p align="center">
  <img src="outputs/document_detection/card1_detected.jpg" width="450">
</p>

---

### 3. Perspective Transformation

The detected document is rectified using a four-point perspective transformation.

<p align="center">
  <img src="outputs/perspective/card1_scanned.jpg" width="450">
</p>

---

### 4. Image Enhancement

Contrast enhancement (CLAHE) and noise reduction are applied before OCR.

<p align="center">
  <img src="outputs/enhancement/card1_enhanced.jpg" width="450">
</p>

---

### 5. OCR Output

The enhanced image is processed using EasyOCR to recognize the document text.

```text
RS EMC
GRHA KEDOYA
Healthcare
We Care with Passion

dr. Rully Ferdiansyah, Sp.THT-BKL (K)

Spesialis Telinga Hidung Tenggorok,
Bedah Kepala Leher

(Konsultan Neurotologi)

Jl. Panjang Arteri 26,
Kedoya Utara,
Jakarta Barat 11520

150 789

infokedoya@emc.id
```

---

### 6. JSON Output

The extracted information is stored in a structured JSON format.

```json
{
  "hospital": "RS EMC",
  "doctor": "dr. Rully Ferdiansyah, Sp.THT-BKL (K)",
  "specialization": "Spesialis Telinga Hidung Tenggorok, Bedah Kepala Leher",
  "address": "Jl. Panjang Arteri 26, Kedoya Utara, Jakarta Barat 11520",
  "phone": "150 789",
  "email": "infokedoya@emc.id"
}
```

## Scenario Testing

| Image | Scenario                     | Detection | OCR |
| ----- | ---------------------------- | --------- | --- |
| card1 | Normal                       | ✅        | ✅  |
| card2 | Rotated                      | ✅        | ✅  |
| card3 | Card with Background Objects | ✅        | ✅  |
| card4 | Low-Light                    | ✅        | ✅  |
| card5 | No Document                  | ❌        | N/A |

## Performance Summary

The application was evaluated using five business card images representing different real-world scenarios, including normal conditions, rotated cards, background clutter, low-light conditions, and images without any document.

| Metric                | Result           |
| --------------------- | ---------------- |
| Total Test Images     | 5                |
| Successfully Detected | 4                |
| Failed Detection      | 1                |
| Detection Accuracy    | 80%              |
| Processing Mode       | Batch Processing |
| OCR Engine            | EasyOCR          |

---

## Assumptions

The current implementation assumes that:

- The target business card is visible and not heavily occluded.
- The business card is approximately rectangular.
- The business card forms the largest valid rectangular contour in the image.
- Images are provided in JPG or PNG format.
- OCR is performed using the English language model.

---

## Trade-offs

Traditional computer vision techniques were selected instead of deep learning methods.

Advantages

- Lightweight implementation
- Fast processing
- No model training required
- Easy to deploy
- Performs well when the document is the dominant rectangular object

Disadvantages:

- Detection accuracy decreases when the business card is not the dominant rectangular object in the scene.
- Multiple business cards cannot be processed simultaneously because the algorithm selects only the largest valid contour.
- Extremely blurred or low-resolution images may reduce contour detection and OCR accuracy.
- Severe occlusion or folded business cards may prevent correct contour detection.
- OCR performance is affected by poor lighting conditions and low image quality.

---

## Limitations

Current limitations include:

- The detector assumes that the business card is the dominant rectangular object in the image.
- Multiple business cards are not supported.
- Heavily occluded or folded cards may not be detected correctly.
- Extremely blurred or low-resolution images may reduce OCR accuracy.
- Curved or non-rectangular documents are not supported.
- OCR accuracy depends on lighting conditions and image quality.

---

## Future Improvements

Possible future enhancements include:

- Deep learning-based document detection (YOLO)
- Multi-document detection
- Multi-language OCR support
- REST API using FastAPI
- Web-based user interface
- GPU acceleration
- Automatic document classification
- Export to PDF

## License

This project is intended for educational purposes and technical assessment demonstrations.
