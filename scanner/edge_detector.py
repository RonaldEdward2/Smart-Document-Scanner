import cv2


def detect_edges(image):

    edges = cv2.Canny(image, threshold1=50, threshold2=150)

    return edges
