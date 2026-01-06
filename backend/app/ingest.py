import os
from pypdf import PdfReader
from app.utils import chunk_text, embed_text
from app.db import collection

PDF_DIR = os.path.join(os.path.dirname(__file__), "../../data/pdfs")

print("📥 Starting PDF ingestion...")
def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text


def ingest_pdfs():
    doc_id = 0

    for file in os.listdir(PDF_DIR):
        if file.endswith(".pdf"):
            full_path = os.path.join(PDF_DIR, file)
            text = read_pdf(full_path)

            chunks = chunk_text(text)

            for chunk in chunks:
                embedding = embed_text(chunk)

                collection.add(
                    documents=[chunk],
                    embeddings=[embedding],
                    metadatas=[{"source": file}],
                    ids=[str(doc_id)]
                )
                doc_id += 1

    print("✅ PDF ingestion completed")

ingest_pdfs()