from flask import Flask, request, render_template
import pickle
import pandas as pd
import json
import os

app = Flask(__name__, template_folder="app/templates", static_folder="app/static")

# Load Model
model_path = os.path.join(os.path.dirname(__file__), 'models', 'model.pkl')
with open(model_path, 'rb') as f:
    model = pickle.load(f)

# Load Real Model Metrics & Features
metadata_path = os.path.join(os.path.dirname(__file__), 'models', 'metadata.json')
try:
    with open(metadata_path, 'r') as f:
        metadata = json.load(f)
except FileNotFoundError:
    metadata = {'metrics': {}, 'features': []}

# Load Real Dataset Statistics
dataset_path = os.path.join(os.path.dirname(__file__), 'house_price_regression_dataset.csv')
try:
    df = pd.read_csv(dataset_path)
    # Generate the statistics table
    stats_df = df.describe().T
    stats_df['feature'] = stats_df.index
    dataset_stats = stats_df[['feature', 'min', 'max', 'mean', 'std']].to_dict('records')

    # Calculate top dashboard cards
    top_stats = {
        'median_price': float(df['House_Price'].median()),
        'avg_sqft': float(df['Square_Footage'].mean()),
        'avg_year': int(df['Year_Built'].mean()),
        'avg_nbh': float(df['Neighborhood_Quality'].mean())
    }
except FileNotFoundError:
    dataset_stats = []
    top_stats = {}

@app.route('/')
def home():
    # Pass the data cleanly as separate variables
    return render_template('index.html',
                           metrics=metadata.get('metrics', {}),
                           features=metadata.get('features', []),
                           dataset_stats=dataset_stats,
                           top_stats=top_stats)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.form.to_dict()
    input_df = pd.DataFrame([data])
    prediction = model.predict(input_df)[0]

    return render_template('index.html',
                           prediction=f"${prediction:,.2f}",
                           prediction_raw=prediction,
                           metrics=metadata.get('metrics', {}),
                           features=metadata.get('features', []),
                           dataset_stats=dataset_stats,
                           top_stats=top_stats)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
