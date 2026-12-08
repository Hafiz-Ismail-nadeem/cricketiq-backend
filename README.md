<div align="center">

# 🏏 Cricket AI & Player Trajectory

### Predict a player's next 5 years. Find their career twin.

Machine-learning powered cricket analytics: forecast **runs, strike rate and batting average**, and discover which legend a player's career most resembles.

<br />

[**🌐 Live Demo**](https://criciqmodel.vercel.app) &nbsp;•&nbsp; [**🐛 Report a Bug**](https://github.com/YOUR-USERNAME/YOUR-REPO/issues)

<br />

![React](https://img.shields.io/badge/React-18-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-5-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CatBoost](https://img.shields.io/badge/CatBoost-FFCC00?style=for-the-badge&logo=catboost&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

---

## 📸 Preview

> Replace these with your own screenshots. Create a `docs/` folder, drop the images in, and keep the file names below (or edit the paths).

<div align="center">

| Home | Predict |
|:---:|:---:|
| ![Home](docs/home.png) | ![Predict](docs/predict.png) |

| Compare | Account |
|:---:|:---:|
| ![Compare](docs/compare.png) | ![Account](docs/account.png) |

</div>

---

## ✨ Features

- 🔮 **5-year trajectory prediction**: forecasts a player's future **runs**, **strike rate** and **batting average** using CatBoost regression models.
- 🧬 **Career twin finder**: a K-Nearest-Neighbours model compares a player's career shape against historical players and returns the most similar one.
- 🔎 **Instant player search**: type a name, get matching players from the dataset.
- ⚖️ **Compare mode**: put two players side by side.
- 👤 **Accounts**: register, log in and manage your profile.
- 🎬 **Cinematic UI**: full-screen video hero, smooth scroll animations and interactive charts.

---

## 🧠 How it works

```
 ┌────────────┐   search / analyze    ┌────────────────┐     ┌──────────────────┐
 │  React UI  │ ────────────────────▶ │  FastAPI       │ ──▶ │ CatBoost models  │
 │  (Vercel)  │ ◀──────────────────── │  (Render)      │     │ runs • SR • avg  │
 └────────────┘      JSON results     │                │ ──▶ │ KNN similarity   │
                                       └────────────────┘     └──────────────────┘
```

1. The user searches for a player in the UI.
2. The frontend sends the selection to the FastAPI backend.
3. The backend builds the feature vector, runs the three CatBoost models (runs, strike rate, average) and the KNN similarity model.
4. Predictions and the most similar historical player come back as JSON and are drawn as charts.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, Framer Motion, Recharts, Lucide Icons |
| Backend | FastAPI, Uvicorn |
| Machine Learning | CatBoost, scikit-learn (KNN + scaler), pandas, NumPy |
| Packaging | Docker |
| Hosting | Vercel (frontend) • Render (backend) |

---

## 🗂️ Project Structure

```
.
├── backend/
│   ├── main.py                  # FastAPI app and endpoints
│   ├── train_models.py          # trains the CatBoost models
│   ├── train_models_scraped.py  # trains on scraped data
│   ├── process_data.py          # cleans the raw dataset
│   ├── process_scraped.py       # cleans scraped data
│   ├── catboost_runs.cbm        # runs model
│   ├── catboost_sr.cbm          # strike-rate model
│   ├── catboost_avg.cbm         # average model
│   ├── knn_*.pkl                # similarity model + scalers
│   ├── requirements.txt
│   └── Dockerfile
└── frontend/
    ├── src/                     # pages and components
    ├── public/                  # static assets (hero video etc.)
    ├── package.json
    └── vite.config.js
```

---

## 🚀 Run it locally

### Prerequisites

- [Python 3.11+](https://www.python.org/downloads/)
- [Node.js 18+](https://nodejs.org/)
- [Git](https://git-scm.com/)

### 1. Clone

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
```

### 2. Start the backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API is now live at **http://127.0.0.1:8000** and interactive docs at **http://127.0.0.1:8000/docs**.

### 3. Start the frontend

Open a **second terminal**:

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173**.

### Environment variables

Create `frontend/.env` (optional locally, required in production):

```env
VITE_API_URL=http://127.0.0.1:8000
```

---

## 🔌 API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/players/search?q=<name>` | Search players by name |
| `POST` | `/analyze` | Returns predicted runs, strike rate, average and the most similar player |

Full interactive documentation (try requests in the browser) is available at `/docs` on the running server.

---

## ☁️ Deployment

| Part | Platform | Notes |
|---|---|---|
| Backend | [Render](https://render.com) (Docker web service) | Free tier sleeps after ~15 min idle, so the first request can take up to a minute |
| Frontend | [Vercel](https://vercel.com) | Set `VITE_API_URL` to the Render URL |

After deploying, add the Vercel URL to the CORS `allow_origins` list in `main.py`.

---

## 🧪 Model Notes

- Three separate CatBoost regressors predict **runs**, **strike rate** and **batting average**.
- A KNN model over scaled career features finds the closest historical player.
- Predictions are statistical estimates based on past performance and **not guarantees**. Injuries, form and selection are not modelled.

---

## 🗺️ Roadmap

- [ ] Bowling analytics
- [ ] Team-level projections
- [ ] Exportable player report (PDF)
- [ ] More formats (T20 / ODI / Test split)

---

## 🤝 Contributing

Pull requests are welcome.

1. Fork the repo
2. Create a branch: `git checkout -b feature/amazing-idea`
3. Commit: `git commit -m "Add amazing idea"`
4. Push: `git push origin feature/amazing-idea`
5. Open a Pull Request

---

## 👤 Author

**Ismail**, student at FAST-NUCES

[![GitHub](https://img.shields.io/badge/GitHub-YOUR--USERNAME-181717?style=flat-square&logo=github)](https://github.com/YOUR-USERNAME)

---

<div align="center">

⭐ If you found this useful, give the repo a star!

</div>
