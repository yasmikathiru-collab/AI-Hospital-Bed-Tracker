import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def occupancy_forecast(df):
    """Predict next occupancy % based on current data."""
    df["Occupancy %"] = (df["Occupied Beds"] / df["Total Beds"]) * 100
    avg_occ = df["Occupancy %"].mean()
    
    X = np.array(range(len(df))).reshape(-1, 1)
    y = df["Occupancy %"].values
    model = LinearRegression()
    model.fit(X, y)
    pred_next = model.predict([[len(df) + 1]])[0]
    
    return avg_occ, round(pred_next, 2)
