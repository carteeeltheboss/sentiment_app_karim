"""API de sentiment et routes RAG lorsque le TP7 est activé."""
import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api import model
from api.schemas import HealthResponse, PredictRequest, PredictResponse

load_dotenv()
RAG_ENABLED = os.getenv("RAG_ENABLED", "0") == "1"

if RAG_ENABLED:
    from api.rag_router import router as rag_router
    from rag.generate import RagPipeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Le modèle est chargé une fois, au démarrage : s'il manque, l'API refuse de démarrer.
    model.load_model()
    if RAG_ENABLED:
        app.state.rag = RagPipeline()
    yield


app = FastAPI(title="sentiment-app", version="0.7.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST"], allow_headers=["*"])

if RAG_ENABLED:
    app.include_router(rag_router)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", model_loaded=model.is_loaded())


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest) -> PredictResponse:
    return PredictResponse(**model.predict(req.text))
