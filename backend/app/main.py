from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.ask import router as ask_router

app = FastAPI(title="RAG Q&A Chatbot")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ask_router, prefix="/ask", tags=["Ask"])
