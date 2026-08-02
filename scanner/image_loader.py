import cv2


def load_image(image_path, width=1000):
    """
    Membaca gambar dan melakukan resize.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Gambar tidak ditemukan: {image_path}")

    h, w = image.shape[:2]

    scale = width / w

    new_width = width
    new_height = int(h * scale)

    resized = cv2.resize(image, (new_width, new_height))

    return resized
