import io
import os
from PIL import Image, UnidentifiedImageError
from transformers import pipeline
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "openai/clip-vit-base-patch32")

# Labels métier passés au modèle en zero-shot
CANDIDATE_LABELS = [
    "une photo nette, propre, bien éclairée et de grande qualité",
    "une photo floue, rayée, défraîchie, ancienne et de mauvaise qualité",
]

LABEL_MAPPING = {
    CANDIDATE_LABELS[0]: "conforme",
    CANDIDATE_LABELS[1]: "defaut",
}

# Le pipeline est chargé une seule fois au démarrage du service, pas à chaque requête
classifier = pipeline("zero-shot-image-classification", model=MODEL_NAME)


class InvalidImageError(Exception):
    """Levée quand le fichier reçu n'est pas une image exploitable."""


def load_image(image_bytes: bytes) -> Image.Image:
    try:
        image = Image.open(io.BytesIO(image_bytes))
        image.verify()  # vérifie l'intégrité sans charger tout le fichier en mémoire
        # verify() invalide l'objet, on doit rouvrir le flux pour l'utiliser ensuite
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        return image
    except UnidentifiedImageError:
        raise InvalidImageError("Le fichier fourni n'est pas une image valide.")


def inspect_image(image_bytes: bytes) -> dict:
    image = load_image(image_bytes)

    results = classifier(image, candidate_labels=CANDIDATE_LABELS)
    top_result = results[0]

    status = LABEL_MAPPING[top_result["label"]]
    confidence = round(top_result["score"], 4)
    label = top_result["label"]

    return {
        "status": status,
        "confidence": confidence,
        "label": label
    }