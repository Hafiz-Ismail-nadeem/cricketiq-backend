<div align="center">
 
# 🏏 Cricket AI & Player Trajectory: Backend
 
### Predict a player's next 5 years. Find their career twin.
 
FastAPI service that forecasts **runs, strike rate and batting average**, and finds which legend a player's career most resembles.
 
<br />
 
[**🌐 Live Demo**](https://criciqmodel.vercel.app) &nbsp;•&nbsp; [**📖 API Docs**](https://cricketiq-api.greensmoke-b995db74.eastasia.azurecontainerapps.io/docs) &nbsp;•&nbsp; [**💻 Frontend Repo**](https://github.com/Hafiz-Ismail-nadeem/cricketiq-frontend) &nbsp;•&nbsp; [**🐛 Report a Bug**](https://github.com/Hafiz-Ismail-nadeem/cricketiq-backend/issues)
 
<br />
 
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CatBoost](https://img.shields.io/badge/CatBoost-FFCC00?style=for-the-badge&logo=catboost&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
 
</div>
 
---
 
## ✨ Features
 
- 🔮 **5-year trajectory prediction**: forecasts a player's future **runs**, **strike rate** and **batting average** using three CatBoost regression models.
- 🧬 **Career twin finder**: a K-Nearest-Neighbours model compares a player's career shape against historical players and returns the most similar one.
- 🔎 **Player search**: returns matching players from the dataset as you type.
- 📖 **Auto-generated docs**: interactive Swagger UI at `/docs`.
 
---
 
## 🧠 How it works
 
```
 ┌────────────┐   search / analyze    ┌────────────────┐     ┌──────────────────┐
 │  React UI  │ ────────────────────▶ │  FastAPI       │ ──▶ │ CatBoost models  │
 │  (Vercel)  │ ◀──────────────────── │  (Azure)       │     │ runs • SR • avg  │
 └────────────┘      JSON results     │                │ ──▶ │ KNN similarity   │
                                       └────────────────┘     └──────────────────┘
```
 
1. The frontend sends the selected player to the API.
2. The backend builds the feature vector and runs the three CatBoost models (runs, strike rate, average) plus the KNN similarity model.
3. Predictions and the most similar historical player are returned as JSON.
 
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| API | FastAPI, Uvicorn, Pydantic |
| Machine Learning | CatBoost, scikit-learn (KNN + scaler), pandas, NumPy, joblib |
| Packaging | Docker |
| CI | GitHub Actions, builds the image and pushes it to GitHub Container Registry (GHCR) |
| Hosting | Azure Container Apps (Azure for Students) |
 
---
 
## 🗂️ Project Structure
 
```
backend/
├── main.py                  # FastAPI app and endpoints
├── train_models.py          # trains the CatBoost models
├── train_models_scraped.py  # trains on scraped data
├── process_data.py          # cleans the raw dataset
├── process_scraped.py       # cleans scraped data
├── catboost_runs.cbm        # runs model
├── catboost_sr.cbm          # strike-rate model
├── catboost_avg.cbm         # average model
├── knn_*.pkl                # similarity model + scalers
├── processed_*.csv          # datasets read by main.py
├── requirements.txt
├── Dockerfile
└── .github/workflows/
    └── build.yml            # builds and pushes the Docker image
```
 
---
 
## 🚀 Run it locally
 
### Prerequisites
 
- [Python 3.9+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
 
### Steps
 
```bash
git clone https://github.com/Hafiz-Ismail-nadeem/cricketiq-backend.git
cd cricketiq-backend
 
python -m venv venv
 
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
 
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
 
API: **http://127.0.0.1:8000**  •  Docs: **http://127.0.0.1:8000/docs**
 
### Run with Docker
 
```bash
docker build -t cricketiq-api .
docker run -p 10000:10000 cricketiq-api
```
 
The container listens on the port set in the `Dockerfile` (`10000`), so open **http://localhost:10000/docs**.
 
---
 
## 🔌 API Reference
 
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/players/search?q=<name>` | Search players by name |
| `POST` | `/analyze` | Returns predicted runs, strike rate, average and the most similar player |
 
Try every request in the browser at `/docs`.
 
---
 
## ☁️ Deployment
 
| Part | Platform |
|---|---|
| Backend | Azure Container Apps, image pulled from GHCR |
| Frontend | [Vercel](https://github.com/Hafiz-Ismail-nadeem/cricketiq-frontend) |
 
**How a deploy works**
 
1. Push to `main`. GitHub Actions (`build.yml`) builds the Docker image and pushes it to `ghcr.io/hafiz-ismail-nadeem/cricketiq-api:latest` (the image name must be lowercase, and the package must be public).
2. First-time creation of the app:
```bash
az containerapp create \
  --name cricketiq-api \
  --resource-group cricketiq-rg \
  --environment cricketiq-api-env \
  --image ghcr.io/hafiz-ismail-nadeem/cricketiq-api:latest \
  --target-port 10000 \
  --ingress external \
  --cpu 1.0 --memory 2.0Gi --min-replicas 0
```
3. After every new build, pull the new image (use a new suffix each time: `v2`, `v3`, ...):
```bash
az containerapp update --name cricketiq-api --resource-group cricketiq-rg \
  --image ghcr.io/hafiz-ismail-nadeem/cricketiq-api:latest --revision-suffix v2
```
 
> ⚠️ The ingress target port in Azure must match the port in the `Dockerfile`. If you change one, change the other:
> `az containerapp ingress update --name cricketiq-api --resource-group cricketiq-rg --target-port <PORT>`
 
**Useful commands**
 
```bash
# keep one copy awake for a demo (set back to 0 afterwards to save credit)
az containerapp update --name cricketiq-api --resource-group cricketiq-rg --min-replicas 1
 
# view logs
az containerapp logs show --name cricketiq-api --resource-group cricketiq-rg --tail 50 --follow false
```
 
> The app scales to zero when idle, so the first request can take 30 to 60 seconds while the models load.
 
**CORS:** `main.py` currently allows all origins. For production, restrict it to the frontend:
 
```python
allow_origins=["https://cricketiq-frontend.vercel.app"]
```
 
---
 
## 🧪 Model Notes
 
- Three separate CatBoost regressors predict **runs**, **strike rate** and **batting average**.
- A KNN model over scaled career features finds the closest historical player.
- Predictions are statistical estimates based on past performance and **not guarantees**. Injuries, form and selection are not modelled.
- The saved scalers were created with a different scikit-learn version than the container uses, which prints an `InconsistentVersionWarning`. Pin `scikit-learn` in `requirements.txt` to the training version to remove it.
 
---
 
## 🗺️ Roadmap
 
- [ ] Bowling analytics
- [ ] Team-level projections
- [ ] Exportable player report (PDF)
- [ ] More formats (T20 / ODI / Test split)
 
---
 
## 👤 Author
 
**Ismail**, student at FAST-NUCES
 
[![GitHub](https://img.shields.io/badge/GitHub-Hafiz--Ismail--nadeem-181717?style=flat-square&logo=github)](https://github.com/Hafiz-Ismail-nadeem)
 
---
 
<div align="center">
 
⭐ If you found this useful, give the repo a star!
 
</div>
 
