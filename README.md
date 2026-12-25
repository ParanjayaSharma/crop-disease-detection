# Crop Disease Detection

A full-stack web application that detects crop diseases from leaf images using a deep learning model.

## Features

- Upload a crop leaf image.
- Predict the disease using a trained CNN model.
- Display the predicted disease and confidence.
- Provide information about detected diseases.
- Supports 17 disease classes across Paddy, Sugarcane, and Wheat.

## Tech Stack

- **Frontend:** Angular, TypeScript, HTML, CSS
- **Backend:** Python, FastAPI
- **Machine Learning:** TensorFlow, Keras, CNN

## Project Structure

```text
crop-disease-detection/
├── backend/
├── frontend/
├── README.md
└── .gitignore
```

## Setup and Run

### 1. Clone the repository

```bash
git clone https://github.com/ParanjayaSharma/crop-disease-detection.git
cd crop-disease-detection
```

### 2. Run the Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Place the trained model in the location described below, then run:

```bash
uvicorn app.main:app --reload --port 8000
```

### 3. Run the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

## Model File

The trained model is not included in this repository because of its file size.

To run the application, place `best_model_finetuned.keras` inside:

```text
backend/app/model/best_model_finetuned.keras
```

## Author

Paranjaya Sharma

GitHub: https://github.com/ParanjayaSharma