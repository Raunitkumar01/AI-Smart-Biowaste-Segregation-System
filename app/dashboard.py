"""
============================================================
AI-Driven Smart Biowaste Segregation System
Professional Dashboard
============================================================
"""

import sys
from pathlib import Path

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))


import tempfile

import streamlit as st

from predict import predict_waste

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI-Driven Smart Biowaste Segregation",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------
# Custom Styling
# ---------------------------------------------------------

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:38px;
    font-weight:bold;
    color:#2E8B57;
}

.sub-title{
    text-align:center;
    font-size:18px;
    color:gray;
    margin-bottom:25px;
}

.metric-card{
    background:#f5f7fa;
    padding:18px;
    border-radius:12px;
    border:1px solid #dddddd;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">♻️ AI-Driven Smart Biowaste Segregation System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">AI + Bioinformatics + Compost Prediction + Environmental Impact Analysis</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------------------------------------------------
# Upload Image
# ---------------------------------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload Waste Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is None:
    st.info("Please upload a waste image to begin the analysis.")
    st.stop()

# ---------------------------------------------------------
# Save Temporary Image
# ---------------------------------------------------------

suffix = Path(uploaded_file.name).suffix

with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
    temp_file.write(uploaded_file.getbuffer())
    image_path = temp_file.name

# ---------------------------------------------------------
# Display Image + Analyze Button
# ---------------------------------------------------------

left_col, right_col = st.columns([0.8,2.2])

with left_col:
    st.image(
        image_path,
        caption="Uploaded Waste Image",
        width=280
    )

with right_col:

    st.subheader("AI Analysis")

    analyze = st.button(
        "🚀 Analyze Waste",
        width="stretch"
    )

if not analyze:
    st.stop()

# ---------------------------------------------------------
# Prediction
# ---------------------------------------------------------

with st.spinner("Running AI Prediction..."):

    result = predict_waste(image_path)

if not result["success"]:
    st.error(result["error"])
    st.stop()

prediction = result["prediction"]
bio = result["bioinformatics"]
compost = result["compost"]
environment = result["environment"]
top_predictions = result["top_predictions"]
confidence = prediction["confidence"]

st.success("Analysis Completed Successfully ✅")

st.divider()

# ==========================================================
# AI Prediction
# ==========================================================

st.header("🤖 AI Prediction")

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric(
        label="Waste Type",
        value=prediction["waste"]
    )

with metric2:
    st.metric(
        label="Confidence",
        value=f"{confidence:.2f}%"
    )

with metric3:
    st.metric(
        label="Prediction Time",
        value=f'{prediction["prediction_time"]:.3f} sec'
    )

st.progress(min(confidence / 100, 1.0))

if confidence >= 90:
    st.success(f"🟢 Excellent Prediction ({confidence:.2f}%)")

elif confidence >= 70:
    st.info(f"🟡 Good Prediction ({confidence:.2f}%)")

elif confidence >= 50:
    st.warning(
        f"🟠 Moderate Prediction ({confidence:.2f}%). "
        "Try using a clearer image."
    )

else:
    st.error(
        f"🔴 Low Prediction Confidence ({confidence:.2f}%). "
        "Please upload another image with better lighting."
    )

st.divider()

# ==========================================================
# Top 3 Predictions
# ==========================================================

st.header("🏆 Top 3 Predictions")

table_data = []

for rank, item in enumerate(top_predictions, start=1):
    table_data.append({
        "Rank": rank,
        "Waste Type": item["class"],
        "Confidence (%)": item["confidence"]
    })

st.dataframe(
    table_data,
    use_container_width=True,
    hide_index=True
)

st.subheader("Prediction Confidence")

chart_data = {
    item["class"]: item["confidence"]
    for item in top_predictions
}

st.bar_chart(chart_data)
# ==========================================================
# Bioinformatics + Compost Recommendation
# ==========================================================

st.divider()

bio_col, compost_col = st.columns(2)

# ----------------------------------------------------------
# Bioinformatics
# ----------------------------------------------------------

with bio_col:

    st.header("🦠 Bioinformatics Analysis")

    st.metric("Category", bio["Category"])

    st.write("### Recommended Treatment")
    st.info(bio["Treatment"])

    if bio["Microbes"]:

        st.write("### Dominant Microorganisms")

        for microbe in bio["Microbes"]:
            st.write(f"• {microbe}")

    st.write("---")

    st.metric("Temperature", bio["Temperature"])
    st.metric("Moisture", bio["Moisture"])
    st.metric("Decomposition", bio["Decomposition"])
    st.metric("Methane Risk", bio["Methane"])
    st.metric("Compost Quality", bio["Compost"])

# ----------------------------------------------------------
# Compost Recommendation
# ----------------------------------------------------------

with compost_col:

    st.header("🌱 Compost Recommendation")

    st.metric("Composting Time", compost["Days"])
    st.metric("Temperature", compost["Temperature"])
    st.metric("Moisture", compost["Moisture"])
    st.metric("Methane Emission", compost["Methane"])
    st.metric("Key Microorganism", compost["Microbe"])

# ==========================================================
# Environmental Impact
# ==========================================================

st.divider()

st.header("🌍 Environmental Impact")

env1, env2, env3 = st.columns(3)

with env1:
    st.metric("CO₂ Saved", environment["CO2"])
    st.metric("Methane", environment["Methane"])

with env2:
    st.metric("Compost Potential", environment["Compost"])
    st.metric("Recyclability", environment["Recyclability"])

with env3:
    st.metric(
        "Landfill Reduction",
        environment["Landfill Reduction"]
    )

    st.metric(
        "Sustainability",
        environment["Sustainability"]
    )

    # ==========================================================
# Analysis Summary
# ==========================================================

st.divider()

st.header("📋 Analysis Summary")

st.success(
    f"""
**Prediction Completed Successfully**

- Waste Type: **{prediction['waste']}**
- Confidence: **{prediction['confidence']:.2f}%**
- Bio Category: **{bio['Category']}**
- Suggested Treatment: **{bio['Treatment']}**
"""
)

# ==========================================================
# Download Results
# ==========================================================

st.divider()

st.header("📥 Download Results")

import json

download_result = {
    "prediction": prediction,
    "top_predictions": top_predictions,
    "bioinformatics": bio,
    "compost": compost,
    "environment": environment
}

st.download_button(
    label="⬇ Download Analysis (JSON)",
    data=json.dumps(download_result, indent=4),
    file_name="biowaste_analysis.json",
    mime="application/json",
    use_container_width=True
)

# ==========================================================
# Footer
# ==========================================================

st.divider()

st.markdown(
    """
    <center>
        <h4>♻️ AI-Driven Smart Biowaste Segregation System</h4>
        <p>
        Developed using <b>TensorFlow</b>, <b>Streamlit</b>, and
        <b>Bioinformatics</b> for sustainable waste management.
        </p>
    </center>
    """,
    unsafe_allow_html=True
)