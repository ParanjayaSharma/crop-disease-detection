# Crop Disease Detection — Full Stack Project

A complete local demo: **FastAPI** backend serving your trained Keras model
(`best_model_finetuned.keras`) + an **Angular** frontend for uploading a leaf
photo and viewing the diagnosis. Built for the 17 classes across Paddy,
Sugarcane, and Wheat.

```
crop-disease-detection/
├── backend/      FastAPI app — model inference, REST API
└── frontend/     Angular app — upload UI, results dashboard
```

## Opening in VS Code

Open `crop-disease-detection.code-workspace` (double-click it, or
`code crop-disease-detection.code-workspace` from a terminal) — this gives
you `backend` and `frontend` as two folders in one window, with:
- A "FastAPI: uvicorn (backend)" entry in the Run & Debug panel (F5) so you
  can set breakpoints in `main.py` / `model_utils.py` instead of only using
  `print()`.
- Recommended extensions prompt (Python, Pylance, Angular Language Service,
  ESLint) on first open.

Select the backend's virtual environment as the Python interpreter:
`Ctrl/Cmd+Shift+P` → "Python: Select Interpreter" → `backend/.venv`
(create that venv first — see the backend steps below).

## Quick start (two terminals)

**Terminal 1 — backend**
```bash
cd backend
# put best_model_finetuned.keras in backend/app/model/ first — see backend/README.md
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 — frontend**
```bash
cd frontend
npm install
npm start
```

Then open **Npm**.

## Before you demo this

1. Copy `best_model_finetuned.keras` into `backend/app/model/`.
2. Open `backend/app/config.py` and confirm `IMAGE_SIZE`, `PREPROCESSING`,
   and `CLASS_NAMES` match what you used in your Colab notebook — this is
   the only part that depends on your specific training setup. Full
   instructions are in the comments at the top of that file.
3. Run a couple of test images from your `valid/` folder through
   http://127.0.0.1:8000/docs first, to sanity-check predictions before
   connecting the Angular UI.

## What this demonstrates (for your internship writeup)

- A trained CNN served behind a clean REST API (FastAPI, Pydantic schemas,
  CORS, file validation, structured JSON responses).
- A decoupled Angular SPA (standalone components, a typed HTTP service layer,
  environment-based config) consuming that API.
- End-to-end flow: image upload → preprocessing → inference → human-readable
  diagnosis + recommendation + confidence breakdown.
