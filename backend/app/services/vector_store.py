import faiss
import numpy as np
import json
import os

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VECTORSTORE_DIR = os.path.join(BASE_DIR, "vectorstore")

def save_vector_store(embeddings, texts, metadata):
    if not os.path.exists(VECTORSTORE_DIR):
        os.makedirs(VECTORSTORE_DIR)

    embeddings = np.array(embeddings).astype("float32")
    d = embeddings.shape[1] if embeddings.size else 384
    index = faiss.IndexFlatL2(d)
    if embeddings.size:
        index.add(embeddings)
    faiss.write_index(index, os.path.join(VECTORSTORE_DIR, "index.faiss"))

    with open(os.path.join(VECTORSTORE_DIR, "metadata.json"), "w") as f:
        json.dump({"texts": texts, "meta": metadata}, f)
