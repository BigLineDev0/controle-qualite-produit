# Contrôle Qualité Produit — API de Vision

Micro-service FastAPI qui classifie une image de produit comme "conforme"
ou "defaut" via un modèle Hugging Face en zero-shot.

## Installation

git clone <repo>
cd controle-qualite-produit
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

## Lancement

uvicorn app.main:app --reload

## Utilisation

POST /inspect-image (multipart/form-data, champ "file")

Réponse :
{
  "status": "defaut",
  "confidence": 0.94,
  "label": "une photo nette, propre, bien éclairée et de grande qualité"
}

## Modèle utilisé

Voir models_evaluation.md pour le choix et la justification.