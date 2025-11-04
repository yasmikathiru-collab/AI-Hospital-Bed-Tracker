import pandas as pd
import random
from datetime import datetime

DATA_PATH = "data/hospital_beds.csv"

def update_bed_data():
    """Simulate random changes in hospital bed occupancy."""
    df = pd.read_csv(DATA_PATH)
    
    for i in range(len(df)):
        change = random.choice([-1, 0, 1])
        new_occupied = df.loc[i, "Occupied Beds"] + change
        total = df.loc[i, "Total Beds"]
        new_occupied = max(0, min(total, new_occupied))
        df.loc[i, "Occupied Beds"] = new_occupied
    
    df["Available Beds"] = df["Total Beds"] - df["Occupied Beds"]
    df["Last Updated"] = datetime.now().strftime("%H:%M:%S")

    df.to_csv(DATA_PATH, index=False)
    return df

def get_current_data():
    """Get the latest simulated data."""
    return pd.read_csv(DATA_PATH)
