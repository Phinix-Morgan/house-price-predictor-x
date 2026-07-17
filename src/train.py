import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
import pickle
import os

df = pd.read_csv("house_price_regression_dataset.csv")

X = df.drop('House_Price', axis=1)
y = df['House_Price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('model', LinearRegression())
])

pipeline.fit(X_train, y_train)

os.makedirs('models', exist_ok=True)
with open('models/model.pkl', 'wb') as f:
    pickle.dump(pipeline, f)

print("Model trained on dataset and saved to models/model.pkl")
