from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.chat_routes import router as chat_router

app = FastAPI(
    title="AI Chatbot API with Gemini",
    description="API para chatbot con IA usando Google Gemini y FastAPI",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(chat_router, tags=["Chat"])

@app.on_event("startup")
async def startup_event():
    print("🤖 AI Chatbot API with Gemini iniciada")
    print("📝 Documentación disponible en: http://localhost:8001/docs")

@app.on_event("shutdown")
async def shutdown_event():
    print("🛑 AI Chatbot API detenida")
