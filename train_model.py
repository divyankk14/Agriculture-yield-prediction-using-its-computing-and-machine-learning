import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

# Set seed for reproducibility
np.random.seed(42)

def generate_synthetic_data(num_rows=1000):
    """
    Generates synthetic agricultural data based on predefined ranges and rules.
    """
    data = {
        'Temperature': np.random.uniform(15, 40, num_rows),
        'Humidity': np.random.uniform(30, 90, num_rows),
        'Soil_Moisture': np.random.uniform(10, 90, num_rows),
        'Nitrogen': np.random.uniform(10, 100, num_rows),
        'Phosphorus': np.random.uniform(10, 100, num_rows),
        'Potassium': np.random.uniform(10, 100, num_rows),
    }
    
    df = pd.DataFrame(data)
    
    # Rule-based labeling
    def get_action(row):
        if row['Soil_Moisture'] < 30:
            return "Turn ON irrigation pump"
        elif row['Soil_Moisture'] > 70:
            return "Turn OFF irrigation pump"
        elif row['Nitrogen'] < 40:
            return "Add Nitrogen fertilizer"
        elif row['Phosphorus'] < 40:
            return "Add Phosphorus fertilizer"
        elif row['Potassium'] < 40:
            return "Add Potassium fertilizer"
        else:
            return "No Action Needed"

    df['Action'] = df.apply(get_action, axis=1)
    return df

def train_and_save_model():
    print("Generating synthetic data...")
    df = generate_synthetic_data(1000)
    
    # Features and Target
    X = df.drop(columns=['Action'])
    y = df['Action']
    
    print("Training DecisionTreeClassifier...")
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)
    
    # Save model
    model_path = 'model.pkl'
    joblib.dump(model, model_path)
    print(f"Model saved as {model_path}")
    
    # Save class names for reference in dashboard
    joblib.dump(X.columns.tolist(), 'features.pkl')
    
    # Display some stats
    print("\nSample Data:")
    print(df.head())
    print("\nTarget Distribution:")
    print(df['Action'].value_counts())

if __name__ == "__main__":
    train_and_save_model()
