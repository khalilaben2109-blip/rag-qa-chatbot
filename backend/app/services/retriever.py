import numpy as np
import faiss
import json
import os

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VECTORSTORE_DIR = os.path.join(BASE_DIR, "vectorstore")

# Cache global pour éviter de recharger à chaque requête
_cached_index = None
_cached_metadata = None

def load_store():
    """Charge le vector store avec cache pour éviter les rechargements."""
    global _cached_index, _cached_metadata
    
    # Si déjà en cache, retourner directement
    if _cached_index is not None and _cached_metadata is not None:
        return _cached_index, _cached_metadata
    
    # Sinon, charger depuis le disque
    index_path = os.path.join(VECTORSTORE_DIR, "index.faiss")
    meta_path = os.path.join(VECTORSTORE_DIR, "metadata.json")
    
    if not os.path.exists(index_path) or not os.path.exists(meta_path):
        raise RuntimeError("Vector store not found. Run ingest first.")
    
    print("⏳ Chargement du vector store en cache...")
    _cached_index = faiss.read_index(index_path)
    
    with open(meta_path, "r") as f:
        _cached_metadata = json.load(f)
    
    print("✓ Vector store chargé en cache (sera réutilisé)")
    return _cached_index, _cached_metadata

def search(query_embed, k=3):
    """Recherche dans le vector store (utilise le cache)."""
    index, metadata = load_store()
    q = np.array([query_embed]).astype("float32")
    distances, indices = index.search(q, k)
    results = []
    for i in indices[0]:
        if i < 0 or i >= len(metadata["texts"]):
            continue
        results.append({"text": metadata["texts"][i], "meta": metadata["meta"][i]})
    return results
