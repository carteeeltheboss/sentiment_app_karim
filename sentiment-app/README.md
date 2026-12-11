# sentiment-app

Analyse de sentiment d'avis clients en français avec FastAPI et Streamlit. Le TP6 déploie l'application avec Docker Compose. Le TP7 ajoute à l'API locale un assistant de cours qui cite les passages retrouvés.

## TP6 · Application de sentiment avec Docker Compose

Depuis ce dossier, avec le moteur Docker Desktop démarré :

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
docker compose up -d --build --wait
```

L'interface est sur [localhost:8501](http://localhost:8501), l'API sur [localhost:8000](http://localhost:8000/docs). Le profil facultatif de suivi se lance avec `docker compose --profile tracking up -d mlflow`.

## TP7 · API locale avec Ollama

L'installation utilise Python 3.12 pour les versions de NumPy et de scikit-learn du projet. Les commandes suivantes préparent un nouveau poste.

```powershell
py -3.12 -m venv .venv
$py = '.venv\Scripts\python.exe'
& $py -m pip install -r requirements-dev.txt
& $py -m pip install torch --index-url https://download.pytorch.org/whl/cpu
& $py -m pip install -r requirements-rag.txt
ollama pull qwen2.5:3b
& $py -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('ibm-granite/granite-embedding-107m-multilingual')"
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
if (-not (Select-String -Path .env -Pattern '^RAG_ENABLED=' -Quiet)) {
    Get-Content .env.rag.example | Add-Content .env
}
if (-not (Test-Path models\model.joblib)) { & $py -m src.train }
& $py verif_tp7.py
& $py -m rag.ingest
```

Avec Ollama démarré, lancer l'API intégrée sur le port 8001, compatible avec la pile TP6 qui utilise le port 8000.

```powershell
.venv\Scripts\python.exe -m uvicorn api.main:app --host 127.0.0.1 --port 8001
```

Sur [localhost:8001/docs](http://localhost:8001/docs), ouvrir `POST /v1/rag/ask` et envoyer :

```json
{"question": "Quelle est la taille maximale d'un chunk dans le cours ?"}
```

`GET /v1/rag/stats` affiche l'état de l'index. `/health` et `/predict` sont également disponibles sur le port 8001. Docker Compose démarre la configuration TP6. La configuration native active le RAG avec `RAG_ENABLED=1` et charge les embeddings du cache avec `HF_HUB_OFFLINE=1`.

## Vérifications

```powershell
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe scripts/smoke_test.py --no-build --keep
.venv\Scripts\python.exe -m rag.eval --recherche
.venv\Scripts\python.exe -m rag.eval
```

## Organisation

| Dossier ou fichier | Contenu |
|---|---|
| `api/` | `main.py` (routes, chargement du modèle au démarrage), `model.py`, `schemas.py` |
| `ui/app.py` | Interface Streamlit ; l'adresse de l'API vient de `API_URL` |
| `src/train.py` | Entraînement sur `data/avis.csv` (40 avis), écrit `models/model.joblib` |
| `tests/test_api.py` | 5 tests de l'API |
| `requirements.txt` | Dépendances de l'API (utilisées par le Dockerfile du TP6) |
| `requirements-dev.txt` | En plus : tests, interface, lecture YAML |
| `appliquer_tp6.py` | Kit du TP6 : `python appliquer_tp6.py --check`, puis `python appliquer_tp6.py` |

## Compte rendu

Le [rapport compilé](docs/RAPPORT_TP6_TP7.pdf) et sa [source LaTeX](docs/RAPPORT_TP6_TP7.tex) présentent les mesures des deux TP. Le modèle de sentiment est régénéré à partir des avis inclus dans le projet. L’index de recherche est construit localement à partir des documents de cours.
