import os
import time
import argparse
import cv2

from scanner.image_loader import load_image
from scanner.preprocessing import (
    to_grayscale,
    gaussian_blur,
)

from scanner.edge_detector import detect_edges
from scanner.contour_detector import find_contours
from scanner.biggest_contour import find_biggest_contour
from scanner.batch_processor import get_image_files

from scanner.perspective_transform import (
    get_document_box,
    perspective_transform,
)

from scanner.enhancement import enhance_document
from scanner.ocr import reader
from scanner.information_extractor import extractor
from scanner.json_writer import writer

# ===========================================================
# Argument Parser
# ===========================================================

parser = argparse.ArgumentParser(description="Smart Document Scanner")

parser.add_argument("--input", required=True, help="Input image or folder")

parser.add_argument("--output", default="outputs", help="Output folder")

parser.add_argument("--show", action="store_true", help="Display processing result")

args = parser.parse_args()

OUTPUT_ROOT = args.output

debug_dir = os.path.join(OUTPUT_ROOT, "debug")
detect_dir = os.path.join(OUTPUT_ROOT, "document_detection")
perspective_dir = os.path.join(OUTPUT_ROOT, "perspective")
enhancement_dir = os.path.join(OUTPUT_ROOT, "enhancement")
ocr_dir = os.path.join(OUTPUT_ROOT, "ocr")
json_dir = os.path.join(OUTPUT_ROOT, "json")

for folder in [
    debug_dir,
    detect_dir,
    perspective_dir,
    enhancement_dir,
    ocr_dir,
    json_dir,
]:
    os.makedirs(folder, exist_ok=True)


# ===========================================================
# PROCESS IMAGE
# ===========================================================


def process_image(image_path):

    start_time = time.perf_counter()

    filename = os.path.splitext(os.path.basename(image_path))[0]

    print(f"\nProcessing : {filename}")

    image = load_image(image_path)

    image_height, image_width = image.shape[:2]

    # ======================================================
    # Preprocessing
    # ======================================================

    gray = to_grayscale(image)

    cv2.imwrite(
        os.path.join(debug_dir, f"{filename}_gray.jpg"),
        gray,
    )

    blur = gaussian_blur(gray)

    cv2.imwrite(
        os.path.join(debug_dir, f"{filename}_blur.jpg"),
        blur,
    )

    edges = detect_edges(blur)

    cv2.imwrite(
        os.path.join(debug_dir, f"{filename}_edges.jpg"),
        edges,
    )

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (5, 5),
    )

    dilate = cv2.dilate(
        edges,
        kernel,
        iterations=1,
    )

    cv2.imwrite(
        os.path.join(debug_dir, f"{filename}_dilate.jpg"),
        dilate,
    )

    closed = cv2.morphologyEx(
        dilate,
        cv2.MORPH_CLOSE,
        kernel,
    )

    cv2.imwrite(
        os.path.join(debug_dir, f"{filename}_closed.jpg"),
        closed,
    )

    # ======================================================
    # Contour
    # ======================================================

    contours = find_contours(closed)

    biggest = find_biggest_contour(contours)

    result = image.copy()

    warped = None
    enhanced = None

    if biggest is None:

        print("❌ Document Not Found")

        cv2.imwrite(
            os.path.join(
                detect_dir,
                f"{filename}_not_found.jpg",
            ),
            result,
        )

        return False

    # ======================================================
    # Document Found
    # ======================================================

    print("✅ Document Found")

    box, rotation_angle = get_document_box(biggest)

    rotation_angle = abs(rotation_angle)

    cv2.drawContours(
        result,
        [box],
        0,
        (0, 255, 0),
        3,
    )

    for point in box:

        x, y = point

        cv2.circle(
            result,
            (x, y),
            6,
            (0, 0, 255),
            -1,
        )

    # ======================================================
    # Perspective
    # ======================================================

    warped = perspective_transform(
        image,
        box,
    )

    perspective_path = os.path.join(
        perspective_dir,
        f"{filename}_scanned.jpg",
    )

    cv2.imwrite(
        perspective_path,
        warped,
    )

    # ======================================================
    # Enhancement
    # ======================================================

    enhanced = enhance_document(
        warped,
    )

    enhancement_path = os.path.join(
        enhancement_dir,
        f"{filename}_enhanced.jpg",
    )

    cv2.imwrite(
        enhancement_path,
        enhanced,
    )

    # ======================================================
    # OCR
    # ======================================================

    ocr_results = reader.read(enhanced)

    ocr_path = os.path.join(
        ocr_dir,
        f"{filename}.txt",
    )

    with open(
        ocr_path,
        "w",
        encoding="utf-8",
    ) as file:

        for item in ocr_results:

            text = item[1]
            confidence = item[2]

            print(f"{text} ({confidence:.3f})")

            file.write(f"{text} ({confidence:.3f})\n")

    # ======================================================
    # Information Extraction
    # ======================================================

    information = extractor.extract(ocr_results)

    processing_time = (time.perf_counter() - start_time) * 1000

    confidences = [item[2] for item in ocr_results]

    if len(confidences):

        ocr_confidence = sum(confidences) / len(confidences)

    else:

        ocr_confidence = 0

    json_path = os.path.join(
        json_dir,
        f"{filename}.json",
    )

    writer.save(
        information,
        json_path,
        True,
        rotation_angle,
        processing_time,
        ocr_confidence,
        image_width,
        image_height,
    )

    cv2.imwrite(
        os.path.join(
            detect_dir,
            f"{filename}_detected.jpg",
        ),
        result,
    )

    # ======================================================
    # Display
    # ======================================================

    if args.show:

        cv2.imshow("Original", image)
        cv2.imshow("Gray", gray)
        cv2.imshow("Blur", blur)
        cv2.imshow("Edges", edges)
        cv2.imshow("Dilate", dilate)
        cv2.imshow("Closed", closed)
        cv2.imshow("Detected", result)
        cv2.imshow("Warped", warped)
        cv2.imshow("Enhanced", enhanced)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

    return True


# ===========================================================
# MAIN
# ===========================================================

print("=" * 50)
print("SMART DOCUMENT SCANNER")
print("=" * 50)

overall_start = time.perf_counter()

image_files = get_image_files(args.input)

print(f"Found {len(image_files)} image(s)")

success = 0
failed = 0

for index, image_path in enumerate(
    image_files,
    start=1,
):

    print(f"\n[{index}/{len(image_files)}]")

    if process_image(image_path):

        success += 1

    else:

        failed += 1

elapsed = time.perf_counter() - overall_start

print("\n" + "=" * 50)
print("PROCESS FINISHED")
print("=" * 50)

print(f"Total Images : {len(image_files)}")
print(f"Success      : {success}")
print(f"Failed       : {failed}")
print(f"Elapsed Time : {elapsed:.2f} seconds")
