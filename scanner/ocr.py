import easyocr


class OCRReader:

    def __init__(self):
        self.reader = easyocr.Reader(
            ["en"],
            gpu=False,
        )

    def read(self, image):

        return self.reader.readtext(
            image,
            detail=1,
            paragraph=False,
        )


reader = OCRReader()
