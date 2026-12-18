# House Price Predictor X

**Estimate a residential property's price from seven numerical housing features using a trained linear regression pipeline.**

A Flask application that combines model inference with an interactive property valuation dashboard, dataset statistics, model diagnostics and a browser-based mortgage estimator. The repository includes the training dataset, serialized model, evaluation metadata, and a Docker deployment configuration.

[Getting started](#getting-started) · [Prediction interface](#prediction-interface) · [Model training](#model-training) · [Deployment](#deployment)

## Overview

The project demonstrates an end-to-end regression workflow: train a scikit-learn pipeline on tabular housing data, serialize preprocessing and model weights together, and serve predictions through a web interface. It estimates the `House_Price` target and displays the result in USD.

### Capabilities

- Predict property value using square footage, bedrooms, bathrooms, construction year, lot size, garage size and neighborhood quality.
- Explore dataset summaries, held-out evaluation metrics and learned regression coefficients.
- Calculate illustrative mortgage payments in the dashboard.
- Run inference from the included model without retraining.
- Retrain the pipeline and regenerate model metadata from the included CSV.

## Getting started

### Prerequisites

| Requirement | Purpose |
| --- | --- |
| Git | Clone the repository (or download the source ZIP). |
| Python 3.12 | Project-pinned Python version; uv can install it. |
| [uv](https://docs.astral.sh/uv/) | Install the locked Python dependencies and run commands. |
| Modern web browser | Access the dashboard. |
| Docker (optional) | Run the containerized Gunicorn service instead of the local environment. |

The application does not require an external API key, database, GPU, Node.js, or environment file. Internet access is required to obtain dependencies; dashboard fonts and icons are also loaded from CDNs.

### 1. Clone and install

```bash
git clone https://github.com/Phinix-Morgan/house-price-predictor-x.git
cd house-price-predictor-x
uv sync --locked
```

If Python 3.12 is not installed, use `uv python install 3.12` before syncing. Run the commands from the repository root.

### 2. Start the application

```bash
uv run python app.py
```

Open **[http://localhost:8000](http://localhost:8000)** in your browser. The model loads from `models/model.pkl` when Flask imports the application. There is no mandatory training step for the supplied model.

Press `Ctrl+C` to stop the development server.

> [!NOTE]
> `main.py` is a placeholder entry point, not the web server. Use `app.py`.

### 3. Make a prediction

1. Enter the seven property features in the prediction dashboard; the form is prefilled with example values.
2. Select **Predict Property Value**.
3. Review the estimated price returned by the model.
4. Explore the mortgage estimate, model metrics and dataset information tabs for context.

## Prediction interface

| Form field | Meaning | Example |
| --- | --- | ---: |
| `Square_Footage` | Interior floor area (sq ft) | 2500 |
| `Num_Bedrooms` | Number of bedrooms | 3 |
| `Num_Bathrooms` | Number of bathrooms | 2 |
| `Year_Built` | Construction year | 1995 |
| `Lot_Size` | Lot area (acres, as labeled in the UI) | 1.5 |
| `Garage_Size` | Garage capacity (cars) | 2 |
| `Neighborhood_Quality` | Neighborhood quality score (1–10) | 7 |

Use the dataset's feature units and plausible values. The current backend does not enforce numeric ranges or return structured validation errors.

### HTTP routes

| Method | Route | Response |
| --- | --- | --- |
| GET | `/` | HTML dashboard with dataset and model summaries |
| POST | `/predict` | HTML dashboard with the formatted price and numeric prediction passed to the template |

The prediction route accepts form-encoded fields, not a JSON request body. All seven fields must be present with numeric values in the model's expected order.

Example from a POSIX shell while the server is running:

```bash
curl -X POST http://localhost:8000/predict \
  -d 'Square_Footage=2500' \
  -d 'Num_Bedrooms=3' \
  -d 'Num_Bathrooms=2' \
  -d 'Year_Built=1995' \
  -d 'Lot_Size=1.5' \
  -d 'Garage_Size=2' \
  -d 'Neighborhood_Quality=7'
```

The response is rendered HTML, not a JSON prediction API.

## Architecture

```mermaid
flowchart LR
    A[Housing CSV] --> B[80/20 train-test split]
    B --> C[Median imputer]
    C --> D[Linear regression]
    D --> E[Pickled pipeline]
    D --> F[Metrics and coefficients JSON]
    G[Property form] --> H[Flask inference]
    E --> H
    H --> I[Rendered price dashboard]
    F --> I
```

### Technology stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Flask, Jinja |
| ML | scikit-learn Pipeline, SimpleImputer, LinearRegression |
| Data | pandas, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Dependency management | uv, pyproject.toml, uv.lock |
| Deployment | Gunicorn, Docker (Python 3.12 slim) |

## Model training

The training script reads `house_price_regression_dataset.csv`, separates `House_Price` from the seven numeric features, and uses an 80/20 train/test split with random seed 42. A median imputer is fitted on training data followed by ordinary linear regression.

To regenerate the supplied artifacts, run:

```bash
uv run python src/train.py
```

This writes:

- `models/model.pkl` — fitted preprocessing and regression pipeline.
- `models/metadata.json` — held-out metrics and signed feature coefficients, sorted by absolute magnitude.

Restart the server after retraining. Replacing artifacts changes the model used for inference.

### Recorded evaluation

Values below are the checked-in results from [models/metadata.json](models/metadata.json), not independently reproduced benchmarks.

| Metric | Held-out test result |
| --- | ---: |
| R² | 0.998 |
| MAE | 8,174.58 |
| RMSE | 10,071.48 |

MAE and RMSE use the target's price units (USD in the UI). R² measures explained variance, not percentage prediction accuracy. Raw regression coefficients reflect different input scales and should not be treated as comparable causal feature importance.

## Deployment

### Docker

Build and run from the repository root:

```bash
docker build -t house-price-predictor .
docker run --rm -p 127.0.0.1:8000:8000 house-price-predictor
```

Open [http://localhost:8000](http://localhost:8000). The Dockerfile installs dependencies with the lockfile and launches Gunicorn with four workers on container port 8000. It uses the committed model and dataset; training is not part of the image build.

### Gunicorn without Docker (Linux/macOS)

```bash
uv run gunicorn --workers 4 --bind 127.0.0.1:8000 app:app
```

The Dockerfile supports overriding the listening port through `PORT`. The direct development launcher uses a fixed port of 8000 and enables debug mode. Use the WSGI server instead for deployment.

## Repository structure

```text
house-price-predictor-x/
├── app/templates/index.html           # Dashboard and prediction form
├── models/
│   ├── model.pkl                     # Fitted regression pipeline
│   └── metadata.json                 # Metrics and coefficients
├── src/train.py                      # Train and export artifacts
├── house_price_regression_dataset.csv # Housing data
├── app.py                            # Flask routes and inference
├── main.py                           # Placeholder entry point
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

## Troubleshooting

| Symptom | Resolution |
| --- | --- |
| Model file missing or incompatible | Confirm the model is present, sync locked dependencies, or retrain from the repository root and restart. |
| Prediction fails | Supply all seven numeric inputs using the exact field names and order shown above. |
| Port already in use | Stop the existing service or publish another host port in Docker (for example, `-p 127.0.0.1:8080:8000`). |
| Missing icons or fonts | Check browser connectivity to the external CDNs. |

## Scope and limitations

This is a regression demonstration with deployment scaffolding, not a certified property appraisal system. The included evaluation is specific to the bundled dataset; geographic transfer, market conditions and out-of-distribution performance have not been established. Mortgage estimates are illustrative.

Before a public deployment, add server-side schema and range validation, error handling, security controls and monitoring. No automated test suite or model registry is included. Load only trusted pickle artifacts, since deserializing them can execute code.

## License

The previous project documentation declared MIT; no standalone license file is present in this repository.
