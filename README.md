# Contrôle Qualité Produit — API de Vision

Micro-service FastAPI qui classifie une image de produit comme "conforme"
ou "defaut" via un modèle Hugging Face en zero-shot.

# Structure du projet

```text
controle-qualite-produit/
│
├── app/
│   ├── main.py
│   └── services.py
│
├── .env.example
├── requirements.txt
├── models_evaluation.md
└── README.md
```

## Installation

```bash
git clone https://github.com/BigLineDev0/controle-qualite-produit.git

cd controle-qualite-produit

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
```

Puis compléter les valeurs :

```dotenv
HF_TOKEN=hf_votre_token
MODEL_NAME=votre_modele
MAX_IMAGE_SIZE_MB=5
```

---

# Lancer le serveur

Depuis la racine du projet :

```bash
uvicorn app.main:app --reload
```

Le serveur sera disponible à l'adresse :

```
http://127.0.0.1:8000
```

---

# Documentation interactive

Swagger UI :

```
http://127.0.0.1:8000/docs
```

Documentation ReDoc :

```
http://127.0.0.1:8000/redoc
```

---

## Utilisation

## POST /inspect-image (multipart/form-data, champ "file")

```json
Réponse :
{
  "status": "defaut",
  "confidence": 0.94,
  "label": "une photo nette, propre, bien éclairée et de grande qualité"
}
```

## Modèle utilisé

Voir models_evaluation.md pour le choix et la justification.