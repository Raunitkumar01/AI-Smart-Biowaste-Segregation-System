"""
============================================================
AI-Driven Smart Biowaste Segregation System
Prediction Engine
============================================================

This module:
1. Loads the trained MobileNetV2 model
2. Classifies uploaded waste images
3. Generates Bioinformatics Analysis
4. Generates Compost Recommendation
5. Generates Environmental Impact Report
"""

from pathlib import Path
import json
import time

import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

from utils.bioinformatics import get_bioinformatics_report
from utils.compost_predictor import predict_compost
from utils.environment import get_environmental_impact

# ============================================================
# Configuration
# ============================================================

MODEL_PATH = Path("models") / "realwaste_classifier.keras"
CLASS_PATH = Path("models") / "class_names.json"

IMAGE_SIZE = (224, 224)

# ============================================================
# Load Model
# ============================================================

# ============================================================
# Load Model
# ============================================================

print("\nLoading AI Model...")

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "realwaste_classifier.keras"
CLASS_PATH = BASE_DIR / "models" / "class_names.json"

try:
    model = tf.keras.models.load_model(MODEL_PATH)

    with open(CLASS_PATH, "r") as f:
        class_names = json.load(f)

    print("Model Loaded Successfully!\n")

except Exception as e:
    raise RuntimeError(
        f"Unable to load model or class names.\n{e}"
    )

# ============================================================
# Image Preprocessing
# ============================================================

def preprocess_image(img_path: str) -> np.ndarray:
    """
    Preprocess image for MobileNetV2.
    """

    img = image.load_img(
        img_path,
        target_size=IMAGE_SIZE
    )

    img_array = image.img_to_array(img)

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        img_array
    )

    return img_array

# ============================================================
# Waste Prediction
# ============================================================

def predict_waste(img_path: str) -> dict:
    """
    Predict waste category.

    Parameters
    ----------
    img_path : str

    Returns
    -------
    dict
    """

    try:

        image_path = Path(img_path)

        if not image_path.exists():

            return {
                "success": False,
                "error": "Image not found."
            }

        img_array = preprocess_image(str(image_path))

        start_time = time.time()

        prediction = model.predict(
            img_array,
            verbose=0
        )

        prediction_time = round(
            time.time() - start_time,
            3
        )

        predicted_index = int(
            np.argmax(prediction)
        )

        predicted_class = class_names[predicted_index]

        confidence = round(
            float(prediction[0][predicted_index]) * 100,
            2
        )

        # ====================================================
        # Top 3 Predictions
        # ====================================================

        top_indices = np.argsort(
            prediction[0]
        )[::-1][:3]

        top_predictions = []

        for idx in top_indices:

            top_predictions.append(
                {
                    "class": class_names[idx],
                    "confidence": round(
                        float(prediction[0][idx]) * 100,
                        2
                    )
                }
            )

        # ====================================================
        # Reports
        # ====================================================

        bio_report = get_bioinformatics_report(
            predicted_class
        )

        compost_report = predict_compost(
            predicted_class
        )

        environment_report = get_environmental_impact(
            predicted_class
        )


                # ====================================================
        # Return Results
        # ====================================================

        return {

            "success": True,

            "prediction": {
                "waste": predicted_class,
                "confidence": confidence,
                "prediction_time": prediction_time
            },

            "top_predictions": top_predictions,

            "bioinformatics": bio_report,

            "compost": compost_report,

            "environment": environment_report

        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


# ============================================================
# Terminal Testing
# ============================================================

def main():

    print("=" * 70)
    print(" AI-Driven Smart Biowaste Segregation System")
    print("=" * 70)

    img_path = input("\nEnter image path: ").strip().strip('"').strip("'")

    result = predict_waste(img_path)

    if not result["success"]:
        print("\nError:", result["error"])
        return

    prediction = result["prediction"]

    print("\n")
    print("=" * 70)
    print(" AI Prediction")
    print("=" * 70)

    print(f"Waste Type      : {prediction['waste']}")
    print(f"Confidence      : {prediction['confidence']} %")
    print(f"Prediction Time : {prediction['prediction_time']} sec")

    print("\nTop 3 Predictions")

    for pred in result["top_predictions"]:
        print(f" • {pred['class']} : {pred['confidence']} %")

    bio = result["bioinformatics"]

    print("\n")
    print("=" * 70)
    print(" Bioinformatics Analysis")
    print("=" * 70)

    print("Category      :", bio["Category"])
    print("Treatment     :", bio["Treatment"])
    print("Temperature   :", bio["Temperature"])
    print("Moisture      :", bio["Moisture"])
    print("Decomposition :", bio["Decomposition"])
    print("Methane       :", bio["Methane"])

    if bio["Microbes"]:

        print("\nRecommended Microorganisms")

        for microbe in bio["Microbes"]:
            print(f" • {microbe}")

    compost = result["compost"]

    print("\n")
    print("=" * 70)
    print(" Compost Recommendation")
    print("=" * 70)

    print("Days        :", compost["Days"])
    print("Temperature :", compost["Temperature"])
    print("Moisture    :", compost["Moisture"])
    print("Methane     :", compost["Methane"])
    print("Key Microbe :", compost["Microbe"])

    environment = result["environment"]

    print("\n")
    print("=" * 70)
    print(" Environmental Impact")
    print("=" * 70)

    print("CO₂ Saved          :", environment["CO2"])
    print("Methane            :", environment["Methane"])
    print("Compost Potential  :", environment["Compost"])
    print("Recyclability      :", environment["Recyclability"])
    print("Landfill Reduction :", environment["Landfill Reduction"])
    print("Sustainability     :", environment["Sustainability"])

    print("\n")
    print("=" * 70)


if __name__ == "__main__":
    main()