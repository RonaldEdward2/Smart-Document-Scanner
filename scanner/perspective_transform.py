import cv2
import numpy as np
import math


def get_document_box(contour):
    """
    Mengambil bounding box minimum beserta rotation angle.
    """

    rect = cv2.minAreaRect(contour)

    box = cv2.boxPoints(rect)

    box = np.intp(box)

    ordered_box = order_points(box)

    tl, tr, br, bl = ordered_box

    dx = tr[0] - tl[0]
    dy = tr[1] - tl[1]

    rotation_angle = math.degrees(math.atan2(dy, dx))

    return box, rotation_angle


def order_points(points):
    """
    Mengurutkan titik menjadi:
    Top-Left,
    Top-Right,
    Bottom-Right,
    Bottom-Left
    """

    points = np.array(points, dtype="float32")

    rect = np.zeros((4, 2), dtype="float32")

    s = points.sum(axis=1)

    rect[0] = points[np.argmin(s)]
    rect[2] = points[np.argmax(s)]

    diff = np.diff(points, axis=1)

    rect[1] = points[np.argmin(diff)]
    rect[3] = points[np.argmax(diff)]

    return rect


def perspective_transform(image, box):
    """
    Meluruskan dokumen menggunakan Perspective Transform.
    """

    rect = order_points(box)

    tl, tr, br, bl = rect

    widthA = np.linalg.norm(br - bl)
    widthB = np.linalg.norm(tr - tl)

    maxWidth = max(int(widthA), int(widthB))

    heightA = np.linalg.norm(tr - br)
    heightB = np.linalg.norm(tl - bl)

    maxHeight = max(int(heightA), int(heightB))

    destination = np.array(
        [
            [0, 0],
            [maxWidth - 1, 0],
            [maxWidth - 1, maxHeight - 1],
            [0, maxHeight - 1],
        ],
        dtype="float32",
    )

    matrix = cv2.getPerspectiveTransform(rect, destination)

    warped = cv2.warpPerspective(
        image,
        matrix,
        (maxWidth, maxHeight),
        flags=cv2.INTER_CUBIC,
    )

    return warped
