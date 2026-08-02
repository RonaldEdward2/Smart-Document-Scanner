import re


class InformationExtractor:

    def __init__(self):
        pass

    def extract(self, ocr_results):

        data = {
            "name": None,
            "company": None,
            "job_title": None,
            "address": None,
            "phone": None,
            "email": None,
        }

        texts = []

        # Ambil hanya text OCR
        for result in ocr_results:
            texts.append(result[1].strip())

        # ==========================================
        # COMPANY
        # ==========================================
        company_parts = []

        for text in texts:

            upper = text.upper()

            if "RS EMC" in upper:
                company_parts.append(text)

            elif "GRHA KEDOYA" in upper:
                company_parts.append(text)

        if company_parts:
            data["company"] = " ".join(company_parts)

        # ==========================================
        # NAME & JOB TITLE
        # ==========================================
        for text in texts:

            if text.lower().startswith("dr"):

                parts = text.split(",")

                if len(parts) >= 2:

                    data["name"] = parts[0].replace("dr:", "dr.").strip()

                    data["job_title"] = ",".join(parts[1:]).strip()

                else:

                    data["name"] = text

                break

        # ==========================================
        # ADDRESS
        # ==========================================
        address_lines = []

        start = False

        for text in texts:

            if "Jl" in text or "Jl." in text:

                start = True

            if start:

                address_lines.append(text)

                if "@" in text:
                    break

        if address_lines:

            address = ", ".join(address_lines)

            address = address.replace("Jl,", "Jl.")

            data["address"] = address

        # ==========================================
        # PHONE
        # ==========================================
        for text in texts:

            phone = re.findall(r"\d[\d ]{5,}", text)

            if phone:

                data["phone"] = phone[0].strip()

                break

        # ==========================================
        # EMAIL
        # ==========================================
        for text in texts:

            if "@" in text:

                email = text

                email = email.replace(" ", ".")

                email = email.replace(".Id", ".id")
                email = email.replace(".ID", ".id")
                email = email.replace(" Id", ".id")
                email = email.replace(" id", ".id")

                email = email.lower()

                data["email"] = email

                break

        return data


extractor = InformationExtractor()
