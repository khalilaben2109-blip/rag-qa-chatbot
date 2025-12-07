from app.services.embeddings import embed_texts
from app.services.retriever import search
import os
from dotenv import load_dotenv

load_dotenv()

# Try to import external services (optional)
try:
    from openai import OpenAI
    openai_client = OpenAI()
    use_openai = True
except Exception:
    use_openai = False

# Try to import local model (optional)
try:
    import ollama
    use_ollama = True
except Exception:
    use_ollama = False

def answer_question(question: str):
    """Génère une réponse à la question avec optimisations de performance."""
    import time
    start_time = time.time()
    
    # 1. Génération de l'embedding (optimisé avec cache du modèle)
    q_embed = embed_texts([question])[0]
    embed_time = time.time() - start_time
    
    # 2. Recherche dans le vector store (optimisé avec cache)
    search_start = time.time()
    contexts = search(q_embed, k=2)  # Réduit de 3 à 2 pour plus de rapidité
    search_time = time.time() - search_start
    
    # Get the most relevant contexts
    if not contexts:
        return "I couldn't find relevant information in the documents.", []
    
    # 3. Reformulation (optimisé - utilise seulement les 2 meilleurs contextes)
    reformat_start = time.time()
    combined_context = "\n\n".join([c["text"] for c in contexts[:2]])
    
    # Priority: Local model > External service > Fallback
    
    # Try local model first
    if use_ollama:
        try:
            text = answer_with_ollama(question, combined_context)
            print("✓ Using local model for response generation")
        except Exception as e:
            print(f"Local model error: {e}")
            text = try_external_or_fallback(question, combined_context)
    else:
        text = try_external_or_fallback(question, combined_context)
    
    reformat_time = time.time() - reformat_start
    total_time = time.time() - start_time
    
    # Log des performances
    print(f"⏱️ Temps: Embedding={embed_time:.2f}s, Search={search_time:.2f}s, Reformat={reformat_time:.2f}s, Total={total_time:.2f}s")
    
    sources = list({c['meta']['source'] for c in contexts})
    return text, sources

def answer_with_ollama(question: str, context: str) -> str:
    """Generate response using local model."""
    prompt = f"""You are a helpful assistant answering questions about Treasure Island.
Based ONLY on the context provided below, answer the question in a clear, concise way (2-3 sentences).
Write as if you're explaining the story to someone. Be natural and informative.

Context from the book:
{context}

Question: {question}

Answer (2-3 sentences):"""
    
    response = ollama.generate(
        model='llama3.2:3b',
        prompt=prompt,
        options={
            'temperature': 0.5,
            'num_predict': 150,
        }
    )
    
    return response['response'].strip()

def try_external_or_fallback(question: str, context: str) -> str:
    """Try external service, fallback to local processing if unavailable."""
    api_key = os.getenv("API_KEY")
    
    if use_openai and api_key and api_key != "your_api_key_here":
        try:
            prompt = f"""Answer questions about Treasure Island based on the context provided.
Based ONLY on the context below, answer the question in a clear, concise way (2-3 sentences).

Context from the book:
{context}

Question: {question}

Answer:"""
            resp = openai_client.chat.completions.create(
                model="gpt-4o-mini", 
                messages=[{"role":"user","content":prompt}],
                max_tokens=200,
                temperature=0.5
            )
            print("✓ Using external service for response generation")
            return resp.choices[0].message.content
        except Exception as e:
            print(f"External service error: {e}")
            return simulate_response(question, context)
    else:
        return simulate_response(question, context)

def simulate_response(question: str, context: str) -> str:
    """
    Generate coherent, human-readable responses by synthesizing information from context.
    Creates natural answers instead of raw PDF excerpts.
    """
    import re
    
    # Clean and normalize the context
    context = context.replace('\n', ' ').replace('  ', ' ').strip()
    context = re.sub(r'\s+', ' ', context)
    
    # Analyze the question type
    question_lower = question.lower()
    
    # Extract the most relevant sentences from context
    sentences = extract_relevant_sentences(context, question_lower)
    
    # Detect question type for better response formatting
    if question_lower.startswith('who'):
        response = format_who_answer(sentences, question_lower)
    elif question_lower.startswith('what'):
        response = format_what_answer(sentences, question_lower)
    elif question_lower.startswith('where'):
        response = format_where_answer(sentences, question_lower)
    elif question_lower.startswith('when'):
        response = format_when_answer(sentences, question_lower)
    elif question_lower.startswith('why') or question_lower.startswith('how'):
        response = format_why_how_answer(sentences, question_lower)
    else:
        response = format_general_answer(sentences, question_lower)
    
    # Add context introduction if response is too raw
    response = polish_response(response, question_lower)
    
    return response

def extract_relevant_sentences(context: str, question: str) -> list:
    """Extract and rank sentences by relevance to the question (optimized for speed)."""
    import re
    
    # Split into sentences (optimisé)
    sentences = [s.strip() for s in re.split(r'[.!?]+', context) if len(s.strip()) > 15]
    
    # Limiter à 10 phrases max pour accélérer
    sentences = sentences[:10]
    
    # Extract keywords from question (ignore common words)
    stop_words = {'who', 'what', 'where', 'when', 'why', 'how', 'is', 'are', 'was', 'were', 
                  'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
    keywords = [w.lower() for w in question.split() if w.lower() not in stop_words and len(w) > 2]
    
    # Score rapide (simplifié)
    scored_sentences = []
    for sentence in sentences:
        sentence_lower = sentence.lower()
        # Score simple : nombre de mots-clés trouvés
        score = sum(1 for kw in keywords if kw in sentence_lower)
        
        # Bonus simple pour longueur
        if 50 < len(sentence) < 300:
            score += 1
            
        scored_sentences.append((score, sentence))
    
    # Sort by score and return top 3 (réduit de 5 à 3)
    scored_sentences.sort(reverse=True, key=lambda x: x[0])
    return [s[1] for s in scored_sentences[:3]]

def format_who_answer(sentences: list, question: str) -> str:
    """Format answer for 'who' questions (optimized)."""
    if not sentences:
        return "I couldn't find specific information about this person in the document."
    
    # Réponse simple et rapide
    return "Based on the text: " + sentences[0]

def format_what_answer(sentences: list, question: str) -> str:
    """Format answer for 'what' questions (optimized)."""
    if not sentences:
        return "I couldn't find specific information about this in the document."
    
    # Réponse rapide : 1-2 phrases max
    if len(sentences) >= 2:
        combined = sentences[0] + ". " + sentences[1]
        return combined[:350]  # Limite simple
    
    return sentences[0]

def format_where_answer(sentences: list, question: str) -> str:
    """Format answer for 'where' questions (optimized)."""
    if not sentences:
        return "I couldn't find specific location information in the document."
    
    # Réponse rapide
    return "Based on the text: " + sentences[0]

def format_when_answer(sentences: list, question: str) -> str:
    """Format answer for 'when' questions (optimized)."""
    if not sentences:
        return "I couldn't find specific timing information in the document."
    
    # Réponse rapide
    return "Based on the text: " + sentences[0]

def format_why_how_answer(sentences: list, question: str) -> str:
    """Format answer for 'why' and 'how' questions (optimized)."""
    if not sentences:
        return "I couldn't find a clear explanation for this in the document."
    
    # Réponse rapide : 2 phrases max
    if len(sentences) >= 2:
        combined = sentences[0] + ". " + sentences[1]
        return "Based on the text: " + combined[:350]
    
    return "Based on the text: " + sentences[0]

def format_general_answer(sentences: list, question: str) -> str:
    """Format answer for general questions (optimized)."""
    if not sentences:
        return "I couldn't find relevant information about this in the document."
    
    # Réponse rapide
    if len(sentences) >= 2:
        return sentences[0] + ". " + sentences[1][:200]
    
    return sentences[0]

def polish_response(response: str, question: str) -> str:
    """Polish the response (optimized for speed)."""
    import re
    
    # Nettoyage minimal
    response = re.sub(r'\s+', ' ', response).strip()
    
    # Assurer un point final
    if not response.endswith(('.', '!', '?')):
        response += "."
    
    # Capitaliser
    if response and response[0].islower():
        response = response[0].upper() + response[1:]
    
    return response
