# RAG Q&A System – Document Question Answering

**Author:** Khalil Aben Boutaieb  
**Branch:** challenge/khalil-aben-boutaieb

Ce projet est un système de questions-réponses intelligent utilisant RAG (Retrieval Augmented Generation).
Il inclut un backend FastAPI, un frontend Next.js, des scripts d'ingestion et Docker.

## 🚀 Installation

### Prérequis
- Python 3.10+ 
- Node.js 18+
- Docker (optionnel)

### Installation des dépendances

**Backend:**
```bash
pip install -r backend/requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

## 📝 Configuration

1. **Documents:**
   - Placer vos documents (PDF, TXT) dans `backend/documents/`

2. **Configuration (optionnel):**
   - Éditer `backend/.env` si nécessaire
   - Le système fonctionne sans configuration externe

## 🔄 Ingestion des documents

Avant la première utilisation, ingérer les documents:
```bash
ingest.bat
```
Ou manuellement:
```bash
cd backend
py -m app.services.ingest
```

## ▶️ Lancement

### Option 1: Lancement local (recommandé)
```bash
start.bat
```

Ou manuellement:

**Terminal 1 - Backend:**
```bash
cd backend
py -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Option 2: Docker
```bash
start-docker.bat
```

Ou manuellement:
```bash
docker-compose up --build
```

## 🌐 Accès

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Documentation API:** http://localhost:8000/docs

## 📁 Structure du projet

```
.
├── backend/
│   ├── app/
│   │   ├── routers/          # Routes API
│   │   ├── services/         # Services (RAG, embeddings, vector store)
│   │   └── main.py           # Point d'entrée FastAPI
│   ├── documents/            # Documents à ingérer
│   ├── vectorstore/          # Base vectorielle (généré)
│   ├── requirements.txt      # Dépendances Python
│   └── .env                  # Configuration
├── frontend/
│   ├── app/                  # Pages Next.js
│   ├── components/           # Composants React
│   ├── lib/                  # Utilitaires
│   └── package.json          # Dépendances Node
├── docker-compose.yml        # Orchestration Docker
├── start.bat                 # Script de lancement local
├── start-docker.bat          # Script de lancement Docker
└── ingest.bat                # Script d'ingestion

```

## 🛠️ Technologies

**Backend:**
- FastAPI
- Sentence Transformers (embeddings)
- FAISS (vector store)
- Reformulation intelligente (sans LLM externe)
- PyMuPDF (lecture PDF)

**Frontend:**
- Next.js 14
- React 18
- TypeScript

**Innovation:**
- ✨ Système de reformulation intelligent sans API externe
- ✨ Extraction et scoring de phrases pertinentes
- ✨ Formatage adaptatif selon le type de question
- ✨ 100% gratuit et hors ligne

## 📖 Utilisation

1. Lancer l'application
2. Ouvrir http://localhost:3000
3. Poser des questions sur vos documents
4. Le système recherche dans le vector store et génère une réponse reformulée

### ✨ Reformulation Intelligente

Le système reformule automatiquement les extraits du PDF en réponses naturelles :

**Exemple :**
- **Question :** "Who is Jim Hawkins?"
- **Réponse :** "Jim Hawkins is the protagonist of the story, a young boy who has been left in charge of the inn by his father and is now on an adventure-filled journey to find buried treasure..."

**Avantages :**
- ✅ Réponses naturelles et compréhensibles
- ✅ Contexte complet et pertinent
- ✅ Adapté au type de question (Who, What, Where, When, Why, How)
- ✅ 100% gratuit, sans API externe
- ✅ Fonctionne hors ligne

## 🔧 Développement

**Ajouter des documents:**
1. Placer les fichiers dans `backend/documents/`
2. Relancer `ingest.bat`

**Modifier le modèle d'embeddings:**
- Éditer `backend/app/services/embeddings.py`

**Personnaliser la reformulation:**
- Éditer `backend/app/services/rag.py` (fonctions de formatage)

## 🧪 Tests

**Tester les réponses reformulées:**
```bash
test_reformulation.bat
```

**Tester tous les composants:**
```bash
test_all.bat
```

## 📚 Documentation Complète

- **GUIDE_UTILISATION.md** - Guide utilisateur complet
- **SOLUTION_FINALE.md** - Solution de reformulation
- **DEMONSTRATION.md** - Tests et résultats
- **PROJET_COMPLET.md** - Vue d'ensemble technique
- **SUCCES_FINAL.md** - Résumé des améliorations
