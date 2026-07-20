"""
============================================================
Compost Prediction Engine
AI-Driven Smart Biowaste Segregation System
============================================================

This module predicts composting conditions based on the
identified waste category.
"""

from pathlib import Path
from typing import Dict, Any

import pandas as pd

# ============================================================
# Configuration
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "compost_data.csv"

# ============================================================
# Load Compost Database
# ============================================================

try:
    COMPOST_DB = pd.read_csv(DATABASE_PATH)
    COMPOST_DB["Waste"] = COMPOST_DB["Waste"].astype(str).str.strip()

except FileNotFoundError:
    raise FileNotFoundError(
        f"Compost database not found: {DATABASE_PATH}"
    )

except Exception as e:
    raise RuntimeError(
        f"Error loading compost database: {e}"
    )

# ============================================================
# Compost Prediction
# ============================================================

def predict_compost(waste_type: str) -> Dict[str, Any]:
    """
    Returns composting recommendations for the predicted waste.
    """

    waste_type = waste_type.strip()

    result = COMPOST_DB[COMPOST_DB["Waste"] == waste_type]

    if result.empty:
        return {
            "Days": "Not Applicable",
            "Methane": "Unknown",
            "Temperature": "N/A",
            "Moisture": "N/A",
            "Microbe": "Not Applicable"
        }

    row = result.iloc[0]

    # ----------------------------
    # Handle missing values
    # ----------------------------

    days = row["Days"]
    if pd.isna(days) or days == 0:
        days = "Not Applicable"
    else:
        days = int(days)

    microbe = row["Microbe"]
    if pd.isna(microbe) or str(microbe).strip() == "":
        microbe = "Not Applicable"

    temperature = row["Temperature"]
    if pd.isna(temperature):
        temperature = "N/A"
    else:
        temperature = f"{temperature} °C"

    moisture = row["Moisture"]
    if pd.isna(moisture):
        moisture = "N/A"
    else:
        moisture = f"{moisture} %"

    methane = row["Methane"]
    if pd.isna(methane):
        methane = "Unknown"

    return {
        "Days": days,
        "Methane": str(methane),
        "Temperature": temperature,
        "Moisture": moisture,
        "Microbe": str(microbe)
    }

# ============================================================
# Testing
# ============================================================

if __name__ == "__main__":

    sample = "Food Organics"

    print("\nTesting Compost Predictor\n")

    result = predict_compost(sample)

    for key, value in result.items():
        print(f"{key}: {value}")