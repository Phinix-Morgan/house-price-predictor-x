<div align="center">

# 🏡 House Price Predictor X

### Production-Ready Machine Learning House Valuation System

Predict residential property prices using a Scikit-Learn Pipeline, Flask, Docker, and an interactive analytics dashboard.

<br>

![Python](https://img.shields.io/badge/Python-3.12-181717?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1-181717?style=for-the-badge&logo=flask)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-181717?style=for-the-badge&logo=scikitlearn)
![Docker](https://img.shields.io/badge/Docker-181717?style=for-the-badge&logo=docker)
![License](https://img.shields.io/badge/MIT-181717?style=for-the-badge)

</div>

---

# Overview

House Price Predictor X is an end-to-end Machine Learning application that estimates residential property values using numerical housing features.

The project demonstrates a production-oriented ML workflow including model training, preprocessing, deployment with Flask, Docker containerization, and a modern analytics dashboard.

---

# Features

## Machine Learning

✔ Linear Regression

✔ Scikit-Learn Pipeline

✔ Missing Value Imputation

✔ Real-Time Predictions

✔ Model Serialization

---

## Backend

✔ Flask

✔ REST Prediction Endpoint

✔ Model Loading

✔ Production Deployment

---

## Frontend

✔ Modern Dashboard

✔ Live Property Valuation

✔ Mortgage Calculator

✔ Feature Importance

✔ Dataset Statistics

✔ API Documentation

✔ Responsive Design

---

## Deployment

✔ Docker

✔ Gunicorn

✔ uv

---

# Architecture

```text
Housing Dataset
        │
        ▼
 Data Cleaning
        │
        ▼
 SimpleImputer
        │
        ▼
 Linear Regression
        │
        ▼
 Model Serialization
        │
        ▼
 Flask Backend
        │
        ▼
 Interactive Dashboard
```

---

# Tech Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Backend | Flask |
| ML | Scikit-Learn |
| Algorithm | Linear Regression |
| Data | Pandas, NumPy |
| Deployment | Docker, Gunicorn |
| Package Manager | uv |

---

# Folder Structure

```text
house-price-predictor-x/

├── app/
│   ├── static/
│   └── templates/
│       └── index.html
│
├── models/
│   └── model.pkl
│
├── src/
│   └── train.py
│
├── app.py
├── Dockerfile
├── pyproject.toml
├── README.md
└── house_price_regression_dataset.csv
```

---

# Model

**Algorithm**

- Linear Regression

**Pipeline**

- SimpleImputer
- Scikit-Learn Pipeline

**Target**

- House Price (USD)

---

# Dashboard

The application includes:

- Property Price Prediction
- Mortgage Estimator
- Feature Importance
- Dataset Statistics
- Model Metrics
- API Documentation
- Live Dashboard Widgets
- Prediction History

---

# REST API

## POST `/predict`

Returns the estimated property value based on submitted housing features.

---

# Local Setup

```bash
git clone https://github.com/Phinix-Morgan/house-price-predictor-x.git

cd house-price-predictor-x

uv sync

uv run python src/train.py

uv run python app.py
```

---

# Docker

```bash
docker build -t house-price-predictor .

docker run -p 8000:8000 house-price-predictor
```

---



# Future Improvements

- Random Forest Comparison
- XGBoost Support
- Explainable AI (SHAP)
- Batch Prediction
- CSV Upload
- User Authentication
- Cloud Deployment

---

# License

MIT License

---

<div align="center">

### Built with Flask • Scikit-Learn • Docker • uv

</div>