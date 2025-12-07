try:
    from sentence_transformers import SentenceTransformer
    import torch
    
    # Charger le modèle une seule fois au démarrage
    print("⏳ Chargement du modèle d'embeddings...")
    
    # Utiliser CPU ou GPU selon disponibilité
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = SentenceTransformer("all-MiniLM-L6-v2", device=device)
    
    print(f"✓ Modèle chargé sur {device}")
    
    def embed_texts(texts):
        """Génère les embeddings avec optimisations."""
        # Convertir en liste si c'est une seule string
        if isinstance(texts, str):
            texts = [texts]
        
        # Encoder avec batch processing et sans gradient (plus rapide)
        with torch.no_grad():
            embeddings = model.encode(
                texts,
                batch_size=32,  # Traiter par batch
                show_progress_bar=False,  # Pas de barre de progression
                convert_to_numpy=True  # Conversion directe en numpy
            )
        
        return embeddings.tolist()
        
except Exception as e:
    print(f"⚠️ Erreur chargement embeddings: {e}")
    # Fallback dummy embeddings (for offline/testing)
    def embed_texts(texts):
        if isinstance(texts, str):
            texts = [texts]
        return [[0.0]*384 for _ in texts]
