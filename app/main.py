import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from dotenv import load_dotenv

from app.services import inspect_image, InvalidImageError

load_dotenv()

MAX_IMAGE_SIZE_MB = int(os.getenv("MAX_IMAGE_SIZE_MB", "5"))
MAX_IMAGE_SIZE_BYTES = MAX_IMAGE_SIZE_MB * 1024 * 1024
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}

app = FastAPI(
    title="Contrôle Qualité Produit - API de Vision",
    description="Micro-service de classification automatique conforme/défaut",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"status": "ok"}


@app.post("/inspect-image")
async def inspect(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Type de fichier non supporté : {file.content_type}. "
                   f"Formats acceptés : {', '.join(ALLOWED_CONTENT_TYPES)}",
        )

    image_bytes = await file.read()

    if len(image_bytes) > MAX_IMAGE_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"Image trop lourde. Taille maximale : {MAX_IMAGE_SIZE_MB} Mo.",
        )

    try:
        result = inspect_image(image_bytes)
    except InvalidImageError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=500, detail="Erreur interne lors de l'analyse de l'image.")

    return result