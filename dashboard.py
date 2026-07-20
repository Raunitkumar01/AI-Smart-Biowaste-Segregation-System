import streamlit as st
import json
import numpy as np
import tensorflow as tf
from PIL import Image

from utils.bioinformatics import get_bioinformatics_report

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Smart Biowaste Segregation",
    page_icon="♻️",
    layout="wide"
)

# ----------------------------------------------------
# Load AI Model
# ----------------------------------------------------

@st.cache_resource
def load_model():

    model = tf.keras.models.load_model("models/realwaste_classifier.keras")

    with open("models/class_names.json", "r") as f:
        class_names = json.load(f)

    return model, class_names


model, class_names = load_model()

# ----------------------------------------------------
# Title
# ----------------------------------------------------

st.title("♻️ AI-Driven Smart Biowaste Segregation")

st.write(
    "Upload a waste image. The AI model will classify the waste and the "
    "Bioinformatics Engine will recommend an appropriate treatment."
)

# ----------------------------------------------------
# Upload Image
# ----------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Waste Image",
    type=["jpg", "jpeg", "png"]
)

# ----------------------------------------------------
# Prediction
# ----------------------------------------------------

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", width=350)

    if st.button("Analyze Waste"):

        img = image.resize((224, 224))

        img = np.array(img)

        img = np.expand_dims(img, axis=0)

        img = tf.keras.applications.mobilenet_v2.preprocess_input(img)

        prediction = model.predict(img, verbose=0)

        predicted_index = np.argmax(prediction)

        confidence = np.max(prediction) * 100

        predicted_class = class_names[predicted_index]

        st.success("Analysis Completed Successfully")

        st.divider()

        st.subheader("AI Prediction")

        st.write("**Waste Type:**", predicted_class)

        st.write("**Confidence:**", f"{confidence:.2f}%")

        # ---------------------------------------------
        # Bioinformatics
        # ---------------------------------------------

        report = get_bioinformatics_report(predicted_class)

        st.divider()

        st.subheader("Bioinformatics Analysis")

        st.write("**Category:**", report["Category"])

        st.write("**Treatment:**", report["Treatment"])

        if report["Category"] == "Organic":

            st.write("### Dominant Microbes")

            for microbe in report["Microbes"]:
                st.write("- ", microbe)

            st.write("**Temperature:**", report["Temperature"])

            st.write("**Moisture:**", report["Moisture"])

            st.write("**Decomposition:**", report["Decomposition"])

            st.write("**Methane Risk:**", report["Methane"])

            st.write("**Compost Quality:**", report["Compost"])