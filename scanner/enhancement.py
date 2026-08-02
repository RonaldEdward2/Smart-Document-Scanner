import cv2


def enhance_document(image):
    """
    Enhancement khusus untuk OCR.
    """

    # ==========================================
    # 1. Grayscale
    # ==========================================
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # ==========================================
    # 2. CLAHE
    # ==========================================
    clahe = cv2.createCLAHE(
        clipLimit=2.5,
        tileGridSize=(8, 8),
    )

    contrast = clahe.apply(gray)

    # ==========================================
    # 3. Denoise
    # ==========================================
    enhanced = cv2.fastNlMeansDenoising(
        contrast,
        None,
        10,
        7,
        21,
    )

    return enhanced
