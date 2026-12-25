# Crop Disease Detection — Frontend (Angular)

A single-page diagnostic UI: drop/upload a leaf photo, get the predicted
disease, confidence, recommendation, and the top-3 alternative classes —
all served by the FastAPI backend in `../backend`.

## Setup

```bash
cd frontend
npm install
```

## Run (dev server)

Make sure the backend is already running on **http://127.0.0.1:8000**
(see `../backend/README.md`), then:

```bash
npm start
```

Open **http://localhost:4200** in your browser.

## Pointing at a different backend URL

If you run the API on a different host/port, edit:

```
src/environments/environment.ts        (dev)
src/environments/environment.prod.ts    (prod build)
```

and change `apiUrl`.

## Project structure

```
src/app/
  app.component.ts/html/css   — the whole UI (upload, preview, results)
  services/prediction.service.ts — talks to the FastAPI /predict endpoint
  models/prediction.model.ts     — TypeScript interfaces matching the API response
```
