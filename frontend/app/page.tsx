"use client";
import ChatBox from "../components/ChatBox";

export default function Home() {
  return (
    <main style={{
      padding: 24,
      minHeight: '100vh',
      backgroundColor: '#f5f5f5'
    }}>
      <div style={{
        maxWidth: 900,
        margin: '0 auto',
        paddingTop: 40
      }}>
        <h1 style={{
          textAlign: 'center',
          color: '#1976d2',
          marginBottom: 8,
          fontSize: 36
        }}>
          📚 Système de Questions-Réponses
        </h1>
        <p style={{
          textAlign: 'center',
          color: '#666',
          marginBottom: 40,
          fontSize: 16
        }}>
          Posez vos questions sur Treasure Island (L'Île au Trésor)
        </p>
        <ChatBox />
        <div style={{
          textAlign: 'center',
          marginTop: 24,
          fontSize: 14,
          color: '#999'
        }}>
          💡 Le système recherche dans le livre et vous donne des réponses précises
        </div>
      </div>
    </main>
  );
}
