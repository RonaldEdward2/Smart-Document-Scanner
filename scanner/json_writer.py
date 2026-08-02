import json
import os


class JSONWriter:

    def __init__(self):
        pass

    def save(
        self,
        fields,
        output_path,
        document_detected,
        rotation_angle,
        processing_time_ms,
        ocr_confidence,
        image_width,
        image_height,
    ):
        """
        Menyimpan metadata beserta hasil ekstraksi ke JSON.
        """

        data = {
            "document_detected": document_detected,
            "rotation_angle": round(rotation_angle, 2),
            "processing_time_ms": round(processing_time_ms, 2),
            "ocr_confidence": round(ocr_confidence, 3),
            "image_width": image_width,
            "image_height": image_height,
            "fields": fields,
        }

        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True,
        )

        with open(
            output_path,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )


writer = JSONWriter()
