from io import BytesIO
from pdfminer.high_level import extract_text_to_fp
import docx
def parse_candidate_from_text(text):
    # very simple parsing logic, update as needed
    import re
    name = re.search(r"Name\s*:\s*(.*)", text)
    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    phone = re.search(r"\+?\d[\d\s]{8,}", text)

    return {
        "name": name.group(1).strip() if name else None,
        "email": email.group(0).strip() if email else None,
        "phone": phone.group(0).strip() if phone else None,
        "raw_text": text
    }


def extract_text_from_pdf_bytes(data: bytes) -> str:
    out = BytesIO()
    extract_text_to_fp(BytesIO(data), out)
    return out.getvalue().decode()


def extract_text_from_docx_bytes(data: bytes) -> str:
    doc = docx.Document(BytesIO(data))
    return "\n".join(p.text for p in doc.paragraphs)
