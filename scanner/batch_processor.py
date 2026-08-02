import os


def get_image_files(dataset_dir):
    """
    Mengambil seluruh file gambar pada folder dataset.
    """

    image_extensions = (
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
    )

    image_files = []

    for filename in os.listdir(dataset_dir):

        if filename.lower().endswith(image_extensions):

            image_files.append(
                os.path.join(
                    dataset_dir,
                    filename,
                )
            )

    image_files.sort()

    return image_files
