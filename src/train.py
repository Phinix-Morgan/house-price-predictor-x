import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import pickle
import json
import os

def main():
    # 1. Load the dataset
    df = pd.read_csv("house_price_regression_dataset.csv")

    X = df.drop('House_Price', axis=1)
    y = df['House_Price']

    # 2. Split the data (80% training, 20% testing)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 3. Create and train the pipeline
    pipeline = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('model', LinearRegression())
    ])

    pipeline.fit(X_train, y_train)

    # 4. Extract Real Metrics (using the test set)
    y_pred = pipeline.predict(X_test)
    
    # Cast to standard Python float to avoid JSON serialization errors with NumPy int64/float64
    metrics = {
        'r2': float(round(r2_score(y_test, y_pred), 3)),
        'mae': float(round(mean_absolute_error(y_test, y_pred), 2)),
        'rmse': float(round(np.sqrt(mean_squared_error(y_test, y_pred)), 2))
    }

    # 5. Extract Feature Importance (Model Coefficients)
    coefs = pipeline.named_steps['model'].coef_
    features = X.columns.tolist()
    
    # Cast coefficients to Python float as well
    feature_importance = [{'name': f, 'value': float(round(c, 2))} for f, c in zip(features, coefs)]
    
    # Sort features by their absolute impact on the price (highest to lowest)
    feature_importance = sorted(feature_importance, key=lambda x: abs(x['value']), reverse=True)

    # 6. Save the Model and Metadata
    os.makedirs('models', exist_ok=True)

    with open('models/model.pkl', 'wb') as f:
        pickle.dump(pipeline, f)

    metadata = {'metrics': metrics, 'features': feature_importance}
    with open('models/metadata.json', 'w') as f:
        json.dump(metadata, f)

    print("Model trained successfully!")
    print("Real metrics and features saved to models/metadata.json")

if __name__ == "__main__":
    main()