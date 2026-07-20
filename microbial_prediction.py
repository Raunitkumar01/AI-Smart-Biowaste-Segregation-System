import pandas as pd
import random

# Load microbial database
db = pd.read_csv("data/microbial_db.csv")

# Ask user for waste type
waste = input("Enter waste type (Organic/Recyclable): ")

# Search database
result = db[db["Waste_Type"].str.lower() == waste.lower()]

if len(result) == 0:
    print("Waste type not found.")
else:
    prediction = result.sample(1).iloc[0]

    print("\n========== MICROBIAL PREDICTION ==========\n")

    print("Waste Type          :", prediction["Waste_Type"])
    print("Dominant Microbe    :", prediction["Dominant_Microbe"])
    print("Treatment           :", prediction["Treatment"])
    print("Decomposition Days  :", prediction["Decomposition_Days"])
    print("Methane Risk        :", prediction["Methane_Risk"])
    print("Compost Quality     :", prediction["Compost_Quality"])

    print("\n=========================================\n")