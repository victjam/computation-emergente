from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.chat_routes import router as chat_router

app = FastAPI(
    title="Keras Chatbot API",
    description="API para chatbot con red neuronal usando TensorFlow/Keras",
    version="3.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3002",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3002",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, tags=["Chat"])

@app.on_event("startup")
async def startup_event():
    print("Keras Chatbot API iniciada")
    print("Documentacion disponible en: http://localhost:8002/docs")

@app.on_event("shutdown")
async def shutdown_event():
    print("Keras Chatbot API detenida")
