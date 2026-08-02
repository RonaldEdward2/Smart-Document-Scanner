import cv2


def find_contours(edges):
    """
    Mencari contour pada gambar.
    """

    contours, hierarchy = cv2.findContours(
        edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    return contours
