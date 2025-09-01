import os
from docx import Document
from PyPDF2 import PdfReader
import pandas as pd

def process_document(filepath, document_id):
    file_extension = os.path.splitext(filepath)[1].lower()
    content = ""
    if file_extension == ".pdf":
        content = extract_text_from_pdf(filepath)
    elif file_extension == ".docx":
        content = extract_text_from_docx(filepath)
    elif file_extension in [".xls", ".xlsx"]:
        content = extract_text_from_excel(filepath)
    elif file_extension == ".txt":
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        raise ValueError("Unsupported file type")

    chunks = chunk_text(content, document_id)
    return chunks

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PdfReader(file)
        for page_num in range(len(reader.pages)):
            text += reader.pages[page_num].extract_text() or ""
    return text

def extract_text_from_docx(docx_path):
    document = Document(docx_path)
    text = []
    for paragraph in document.paragraphs:
        text.append(paragraph.text)
    return "\n".join(text)

def extract_text_from_excel(excel_path):
    df = pd.read_excel(excel_path)
    return df.to_string()

def chunk_text(text, document_id, chunk_size=500, overlap=50):
    chunks = []
    words = text.split()
    i = 0
    chunk_id_counter = 0
    while i < len(words):
        chunk_end = min(i + chunk_size, len(words))
        chunk_content = " ".join(words[i:chunk_end])
        chunks.append({
            "document_id": document_id,
            "chunk_id": f"{document_id}_chunk_{chunk_id_counter}",
            "content": chunk_content
        })
        i += chunk_size - overlap
        chunk_id_counter += 1
    return chunks


