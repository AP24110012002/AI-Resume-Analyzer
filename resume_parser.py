from io import BytesIO
from pypdf import PdfReader
from docx import Document
import re


def clean_text(text):
    text = text.replace("\x00", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_text(uploaded_file):
    file_name = uploaded_file.name.lower()
    file_data = uploaded_file.getvalue()

    if file_name.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_data))

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif file_name.endswith(".docx"):
        document = Document(BytesIO(file_data))

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    return clean_text(text)