import cv2


def find_biggest_contour(contours):

    biggest = None
    max_area = 0

    print("=" * 50)

    for i, contour in enumerate(contours):

        area = cv2.contourArea(contour)

        if area < 1000:
            continue

        perimeter = cv2.arcLength(contour, True)

        approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

        print(f"{i+1}. Area = {area:.0f} | Titik = {len(approx)}")

        if len(approx) == 4 and area > max_area:

            biggest = approx
            max_area = area

    if biggest is not None:
        print("✅ Kartu ditemukan")
    else:
        print("❌ Kartu tidak ditemukan")

    return biggest
