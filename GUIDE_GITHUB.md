# 📦 Guide de Soumission GitHub

## 🎯 Objectif

Créer un repository public GitHub avec la branch `challenge/khalil-aben-boutaieb`

---

## 📝 Étapes à Suivre

### Étape 1 : Vérifier Git

```bash
git --version
```

Si Git n'est pas installé, télécharger depuis : https://git-scm.com/

---

### Étape 2 : Initialiser le Repository (si pas déjà fait)

```bash
# Vérifier si Git est déjà initialisé
git status
```

Si pas initialisé :
```bash
git init
```

---

### Étape 3 : Créer le Repository sur GitHub

1. Aller sur https://github.com
2. Cliquer sur "New repository" (bouton vert)
3. Nom du repository : `rag-qa-chatbot` (ou le nom demandé)
4. Description : "RAG Q&A System - Coding Challenge"
5. **Visibilité : PUBLIC** ✅
6. **NE PAS** cocher "Initialize with README" (on a déjà un README)
7. Cliquer sur "Create repository"

---

### Étape 4 : Configurer Git (si première fois)

```bash
git config --global user.name "Khalil Aben Boutaieb"
git config --global user.email "votre.email@example.com"
```

---

### Étape 5 : Créer la Branch Challenge

```bash
# Créer et basculer sur la branch challenge
git checkout -b challenge/khalil-aben-boutaieb
```

---

### Étape 6 : Ajouter les Fichiers

```bash
# Ajouter tous les fichiers
git add .

# Vérifier ce qui sera commité
git status
```

---

### Étape 7 : Créer le Premier Commit

```bash
git commit -m "Initial commit: RAG Q&A System - Complete implementation

- Backend FastAPI with POST /ask endpoint
- Frontend Next.js with chat interface
- Full RAG pipeline (embeddings, chunking, FAISS vector store)
- Docker support with docker.sh
- Performance optimizations (< 1s response time)
- Intelligent reformulation system
- Timestamps and response time tracking
- Complete documentation"
```

---

### Étape 8 : Lier au Repository GitHub

Remplacer `YOUR_USERNAME` par votre nom d'utilisateur GitHub :

```bash
git remote add origin https://github.com/YOUR_USERNAME/rag-qa-chatbot.git
```

Exemple :
```bash
git remote add origin https://github.com/khalilabenboutaieb/rag-qa-chatbot.git
```

---

### Étape 9 : Pousser le Code

```bash
# Pousser la branch challenge
git push -u origin challenge/khalil-aben-boutaieb
```

Si demandé, entrer vos identifiants GitHub.

**Note :** Si vous avez l'authentification à deux facteurs, vous devrez créer un Personal Access Token :
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Cocher "repo"
4. Utiliser le token comme mot de passe

---

### Étape 10 : Vérifier sur GitHub

1. Aller sur votre repository : `https://github.com/YOUR_USERNAME/rag-qa-chatbot`
2. Vérifier que la branch `challenge/khalil-aben-boutaieb` existe
3. Vérifier que tous les fichiers sont présents
4. Vérifier que le repository est PUBLIC

---

## 🔍 Vérifications Finales

### Checklist GitHub

- [ ] Repository créé et PUBLIC
- [ ] Branch `challenge/khalil-aben-boutaieb` existe
- [ ] Tous les fichiers sont présents
- [ ] README.md s'affiche correctement
- [ ] docker.sh est présent
- [ ] docker-compose.yml est présent
- [ ] /backend et /frontend sont présents

### Tester le Clone

Sur une autre machine ou dossier :

```bash
git clone https://github.com/YOUR_USERNAME/rag-qa-chatbot.git
cd rag-qa-chatbot
git checkout challenge/khalil-aben-boutaieb
```

Vérifier que tout fonctionne :

```bash
# Tester Docker
./docker.sh build
./docker.sh up
./docker.sh ingest
```

---

## 📧 Soumission

Une fois le repository prêt, envoyer :

**Sujet :** RAG Q&A Chatbot - Challenge Submission

**Message :**
```
Bonjour,

Voici ma soumission pour le challenge RAG Q&A Chatbot :

Repository : https://github.com/YOUR_USERNAME/rag-qa-chatbot
Branch : challenge/khalil-aben-boutaieb

Le projet inclut :
- Backend FastAPI avec endpoint POST /ask
- Frontend Next.js avec interface chat
- Pipeline RAG complet (embeddings, chunking, FAISS)
- Support Docker complet (docker.sh)
- Optimisations de performance (< 1s)
- Documentation complète

Je suis disponible pour une démo live.

Cordialement,
Khalil Aben Boutaieb
```

---

## 🛠️ Commandes Utiles

### Voir l'historique des commits
```bash
git log --oneline
```

### Voir les branches
```bash
git branch -a
```

### Voir les fichiers modifiés
```bash
git status
```

### Ajouter des fichiers oubliés
```bash
git add fichier.txt
git commit -m "Add missing file"
git push
```

### Modifier le dernier commit
```bash
git commit --amend -m "Nouveau message"
git push --force
```

---

## ⚠️ Fichiers à NE PAS Pousser

Vérifier que `.gitignore` contient :

```
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/

# Node
node_modules/
.next/
npm-debug.log*

# Environment
.env
*.env.local

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Vector store (trop gros)
backend/vectorstore/
```

**Important :** Ne pas pousser :
- Les clés API (déjà masquées dans .env)
- node_modules (trop gros)
- vectorstore (sera généré avec ./docker.sh ingest)

---

## 🎉 Félicitations !

Une fois ces étapes complétées, votre projet sera :
- ✅ Sur GitHub
- ✅ Public
- ✅ Sur la bonne branch
- ✅ Prêt pour soumission
- ✅ Prêt pour démo

---

**Date :** 2025-12-04  
**Status :** Guide complet  
**Prochaine étape :** Exécuter les commandes ci-dessus
