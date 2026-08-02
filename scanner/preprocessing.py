import cv2


def to_grayscale(image):
    """
    Mengubah gambar RGB/BGR menjadi grayscale.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return gray


def gaussian_blur(gray):
    """
    Mengurangi noise menggunakan Gaussian Blur.
    """

    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    return blur


def adaptive_threshold(gray):

    threshold = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        11,
        2,
    )

    return threshold


def morphological_close(image):

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))

    closed = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)

    return closed
