from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.chat_routes import router as chat_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Rule-Based Chatbot API iniciada")
    print("Documentacion disponible en: http://localhost:8000/docs")
    yield
    print("Rule-Based Chatbot API detenida")

app = FastAPI(
    title="Rule-Based Chatbot API",
    description="API para chatbot basado en reglas usando FastAPI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, tags=["Chat"])
