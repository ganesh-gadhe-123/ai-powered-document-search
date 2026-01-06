import chromadb

client = chromadb.Client(
    settings=chromadb.Settings(
        persist_directory="./chroma_db"
    )
)

# client = chromadb.Client()
collection = client.get_or_create_collection(
    name="pdf_documents"
)
