from flask import Flask, request, render_template
import pickle
import pandas as pd
import os

app = Flask(__name__, template_folder="app/templates", static_folder="app/static")

model_path = os.path.join(os.path.dirname(__file__), 'models', 'model.pkl')
with open(model_path, 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.form.to_dict()
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    return render_template('index.html', prediction=f"${prediction:,.2f}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
