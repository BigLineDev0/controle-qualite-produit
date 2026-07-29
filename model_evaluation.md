# Évaluation des modèles candidats

## Modèle 1 : openai/clip-vit-base-patch32

* **Lien :** https://huggingface.co/openai/clip-vit-base-patch32
* **Architecture :** CLIP (Image + Texte)
* **Taille :** ~605 Mo
* **Licence :** MIT (usage commercial autorisé)
* **Avantages :**

  * Compatible avec la classification **Zero-Shot**.
  * Aucun réentraînement nécessaire.
  * Les classes peuvent être définies en langage naturel (ex. : *"a flawless product"* ou *"a defective product"*).
* **Inconvénient :**

  * Plus lourd et plus lent sur CPU.

---

## Modèle 2 : google/vit-base-patch16-224

* **Lien :** https://huggingface.co/google/vit-base-patch16-224
* **Architecture :** Vision Transformer (ViT)
* **Taille :** 86 millions de parametres
* **Licence :** Apache 2.0 (usage commercial autorisé)
* **Avantages :**

  * Léger et performant.
  * Très utilisé pour la classification d'images.
* **Inconvénient :**

  * Nécessite un **fine-tuning** pour reconnaître des produits conformes ou défectueux.

---

## Comparatif

| Critère                | CLIP    | ViT              |
| ---------------------- | ------- | ---------------- |
| Taille                 | ~605 Mo | ~330 Mo          |
| Licence                | MIT     | Apache 2.0       |
| Usage commercial       | Oui     | Oui              |
| Zero-Shot              | Oui     | Non            |
| Fine-tuning nécessaire | Non     | Oui            |
| Adapté à l'atelier     | Oui     | Partiellement |

---

# Choix du modèle

**Modèle retenu : `openai/clip-vit-base-patch32`**

### Justification

CLIP a été retenu car il permet une **classification Zero-Shot**, c'est-à-dire qu'il peut comparer une image à des descriptions textuelles sans nécessiter de réentraînement. Cette approche est idéale pour cet atelier, puisqu'aucun dataset de produits conformes ou défectueux n'est fourni. Bien qu'il soit plus volumineux que ViT, il répond mieux aux objectifs du projet et offre une solution flexible et rapide à mettre en œuvre.
