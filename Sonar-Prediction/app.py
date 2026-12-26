
import streamlit as st
import pickle
import numpy as np

st.set_page_config(
    page_title="Sonar AI Detector",
    page_icon="📡",
    layout="wide"
)

with open("Sonar_SVM_Model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("📡 SONAR AI DETECTOR")
st.caption("Machine Learning | Rock vs Mine Classification")

st.divider()

st.markdown("### Enter Sonar Readings")
st.write("Provide all 60 numerical readings (between 0 and 1).")

readings = []

for row in range(20):
    cols = st.columns(3)

    for col_index, col in enumerate(cols):
        i = row * 3 + col_index

        with col:
            value = st.number_input(
                f"Reading {i + 1}",
                min_value=0.0,
                max_value=1.0,
                value=0.0,
                step=0.01,
                key=f"reading_{i}"
            )

            readings.append(value)

st.divider()

if st.button("🔍 ANALYZE SONAR DATA", use_container_width=True):

    input_data = np.array(readings).reshape(1, -1)

    prediction = model.predict(input_data)[0]

    st.subheader("Analysis Result")

    if prediction == "R":
        st.success("🪨 ROCK DETECTED")
    else:
        st.error("⚠️ MINE DETECTED")

    st.write("Prediction:", prediction)
