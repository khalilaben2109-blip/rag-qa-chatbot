"use client";
import { useState } from "react";
import { askQuestion } from "../lib/api";

interface Message {
  role: string;
  content: string;
  sources?: string[];
  timestamp: string;
  responseTime?: number; // en millisecondes
}

export default function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  
  async function sendMessage() {
    if (!input.trim() || loading) return;
    
    // Timestamp de l'envoi du message utilisateur
    const sentTime = new Date();
    const userMsg = { 
      role: "user", 
      content: input,
      timestamp: sentTime.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })
    };
    setMessages(prev => [...prev, userMsg]);
    setInput("");
    setLoading(true);
    
    // Démarrer le chronomètre
    const startTime = Date.now();
    
    try {
      const res = await askQuestion(input);
      
      // Calculer le temps de réponse
      const endTime = Date.now();
      const responseTime = endTime - startTime;
      const receivedTime = new Date();
      
      const botMsg = { 
        role: "assistant", 
        content: res.answer || "Pas de réponse disponible", 
        sources: res.sources || [],
        timestamp: receivedTime.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }),
        responseTime: responseTime
      };
      setMessages(prev => [...prev, botMsg]);
    } catch (error) {
      const endTime = Date.now();
      const responseTime = endTime - startTime;
      const receivedTime = new Date();
      
      const errorMsg = { 
        role: "assistant", 
        content: "Erreur: Impossible de contacter le serveur. Vérifiez que le backend est lancé.",
        timestamp: receivedTime.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }),
        responseTime: responseTime
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  }
  return (
    <div style={{maxWidth: 800, margin: '0 auto'}}>
      <div style={{
        border: '1px solid #ddd', 
        borderRadius: 8,
        height: 500, 
        overflow: 'auto', 
        padding: 16,
        backgroundColor: '#f9f9f9',
        marginBottom: 16
      }}>
        {messages.length === 0 && (
          <div style={{color: '#999', textAlign: 'center', marginTop: 100}}>
            <p>💬 Posez une question sur Treasure Island</p>
            <p style={{fontSize: 14}}>Exemples: "Who is Jim Hawkins?", "What is the story about?"</p>
          </div>
        )}
        {messages.map((m,i) => (
          <div key={i} style={{
            marginBottom: 16,
            padding: 12,
            borderRadius: 8,
            backgroundColor: m.role === 'user' ? '#e3f2fd' : '#fff',
            border: m.role === 'user' ? '1px solid #2196f3' : '1px solid #ddd'
          }}>
            <div style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              marginBottom: 8
            }}>
              <div style={{
                fontWeight: 'bold',
                color: m.role === 'user' ? '#1976d2' : '#333'
              }}>
                {m.role === 'user' ? '👤 Vous' : '💬 Système'}
              </div>
              <div style={{
                fontSize: 12,
                color: '#999',
                fontWeight: 'normal'
              }}>
                🕐 {m.timestamp}
              </div>
            </div>
            <div style={{
              whiteSpace: 'pre-wrap',
              lineHeight: 1.6,
              color: '#333'
            }}>
              {m.content}
            </div>
            {m.sources && m.sources.length > 0 && (
              <div style={{
                fontSize: 12,
                color: '#666',
                marginTop: 8,
                paddingTop: 8,
                borderTop: '1px solid #eee'
              }}>
                📚 Sources: {m.sources.join(', ')}
              </div>
            )}
            {m.responseTime !== undefined && (
              <div style={{
                fontSize: 11,
                color: '#999',
                marginTop: 8,
                paddingTop: 8,
                borderTop: '1px solid #eee',
                fontStyle: 'italic'
              }}>
                ⏱️ Temps de réponse: {(m.responseTime / 1000).toFixed(2)}s
              </div>
            )}
          </div>
        ))}
        {loading && (
          <div style={{textAlign: 'center', color: '#999'}}>
            <p>🔍 Recherche en cours...</p>
          </div>
        )}
      </div>
      <div style={{display:'flex', gap: 8}}>
        <input 
          style={{
            flex: 1, 
            padding: 12,
            fontSize: 16,
            border: '1px solid #ddd',
            borderRadius: 8,
            outline: 'none'
          }} 
          value={input} 
          onChange={e=>setInput(e.target.value)}
          onKeyPress={e => e.key === 'Enter' && sendMessage()}
          placeholder="Posez votre question sur Treasure Island..."
          disabled={loading}
        />
        <button 
          onClick={sendMessage} 
          style={{
            padding: '12px 24px',
            fontSize: 16,
            backgroundColor: loading ? '#ccc' : '#2196f3',
            color: 'white',
            border: 'none',
            borderRadius: 8,
            cursor: loading ? 'not-allowed' : 'pointer',
            fontWeight: 'bold'
          }}
          disabled={loading}
        >
          {loading ? "⏳" : "Envoyer"}
        </button>
      </div>
    </div>
  );
}
