# Simple FastAPI App (Render Ready)

A minimal FastAPI service with 2 endpoints, configured for deployment on [Render](https://render.com).

## Endpoints

- `GET /` — Health check / welcome message
- `GET /greet` — Returns a greeting for a hardcoded name
- `GET /say` — Returns `"i said from render"`

Interactive docs are also available at `/docs`.

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Visit:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/greet
- http://127.0.0.1:8000/docs

## Deploy on Render

1. Push this repository to GitHub (or GitLab/Bitbucket).
2. In the [Render Dashboard](https://dashboard.render.com), either:
   - **Blueprint (easiest):** Click **New → Blueprint**, select your repo, and Render will automatically read `render.yaml`.
   - **Manual Web Service:** Click **New → Web Service**, select your repo, and set:
     - **Runtime:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
     - **Instance Type:** Free
3. Click **Deploy** and test `https://<your-service>.onrender.com/` and `https://<your-service>.onrender.com/greet`.
