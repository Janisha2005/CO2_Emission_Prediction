from pathlib import Path

import joblib
import numpy as np
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "co2_pipeline.pkl"


@st.cache_resource
def load_pipeline():
    return joblib.load(MODEL_PATH)


st.set_page_config(page_title="CO2 Emission Predictor", layout="wide")

if not MODEL_PATH.is_file():
    st.error(f"Trained model file not found: {MODEL_PATH.name}")
    st.info("Restore co2_pipeline.pkl to the project directory before starting the application.")
    st.stop()

try:
    pipe = load_pipeline()
except Exception as exc:
    st.error(f"The trained pipeline could not be loaded ({type(exc).__name__}). Verify that the artifact matches the installed scikit-learn version.")
    st.stop()

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://marvel-b1-cdn.bc0a.com/f00000000269980/s18391.pcdn.co/wp-content/uploads/2023/04/Co2-emissions-EVs-sustainability-1400-1000x500.jpg");
        background-size: cover;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("CO₂ Emission Predictor")
st.write(
    "Estimate vehicle CO₂ emissions from engine size, cylinder count, "
    "and combined fuel consumption using a trained polynomial-regression pipeline."
)

engine_size = st.number_input("Engine Size (Liters)", 0.5, 8.0, 2.0)
cylinders = st.number_input("Cylinders", 2, 16, 4)
fuel_consumption = st.number_input("Fuel Consumption (L/100 km)", 1.0, 30.0, 8.0)

if st.button("Predict CO₂ Emission"):
    input_data = np.array([[engine_size, cylinders, fuel_consumption]], dtype=float)

    try:
        prediction = float(pipe.predict(input_data)[0])
        if not np.isfinite(prediction):
            st.error("The model returned a non-finite prediction. Check the input values and trained pipeline.")
            st.stop()
        st.success(f"Predicted CO₂ Emission: {prediction:.2f} g/km")
        st.caption("This is a model estimate for the supplied vehicle inputs, not a certified emissions measurement.")
    except Exception as exc:
        st.error(f"Prediction failed ({type(exc).__name__}). Check the model file and expected feature schema.")
