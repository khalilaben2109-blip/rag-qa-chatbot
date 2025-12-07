import os
from app.services.chunker import chunk_text
from app.services.embeddings import embed_texts
from app.services.vector_store import save_vector_store
from app.services.fileio import read_file

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")

def main():
    texts = []
    metadata = []
    if not os.path.exists(DOCUMENTS_DIR):
        print("No documents directory found. Place files in backend/documents and retry.")
        return

    for file in os.listdir(DOCUMENTS_DIR):
        full_path = os.path.join(DOCUMENTS_DIR, file)
        content = read_file(full_path)
        chunks = chunk_text(content)
        texts.extend(chunks)
        metadata.extend([{"source": file}] * len(chunks))

    embeddings = embed_texts(texts)
    save_vector_store(embeddings, texts, metadata)
    print(f"Ingested {len(texts)} chunks.")

if __name__ == '__main__':
    main()
