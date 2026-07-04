import os
from PyPDF2 import PdfReader
from docx import Document

def extract_text(file_path):

    ext = os.path.splitext(file_path)[1].lower()

    text = ""

    if ext == ".pdf":
        reader = PdfReader(file_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif ext in [".doc", ".docx"]:

        doc = Document(file_path)

        for para in doc.paragraphs:
            text += para.text + "\n"

    return text