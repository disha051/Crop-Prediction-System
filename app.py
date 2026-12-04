
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(page_title="Crop Prediction", page_icon="🌾", layout="wide")

# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
IMAGE_DIR = BASE_DIR / "static"

# Load model, scaler and dataset
@st.cache_resource
def load_models():
    scaler = joblib.load(MODEL_DIR / "standard_scaler")
    model = joblib.load(MODEL_DIR / "kmeans_model")
    return scaler, model

@st.cache_data
def load_data():
    return pd.read_csv(MODEL_DIR / "_app_data.csv")

# Crop information
crop_details = {
    "rice": ["Major cereal crop", "Clayey soil", "High water", "Kharif"],
    "maize": ["Used for food and fodder", "Loamy soil", "Moderate water", "Kharif"],
    "chickpea": ["Protein-rich pulse", "Sandy loam", "Low water", "Rabi"],
    "kidney beans": ["Protein-rich legume", "Loamy soil", "Moderate water", "Kharif"],
    "pigeon peas": ["Important pulse crop", "Sandy loam", "Moderate water", "Kharif"],
    "moth beans": ["Drought-resistant pulse", "Sandy soil", "Low water", "Kharif"],
    "mung bean": ["Short-duration pulse", "Loamy soil", "Moderate water", "Summer"],
    "black gram": ["Protein-rich pulse", "Clay loam", "Moderate water", "Kharif"],
    "lentil": ["Nutritious pulse crop", "Loamy soil", "Low water", "Rabi"],
    "pomegranate": ["Nutritious fruit crop", "Well-drained soil", "Moderate water", "Summer"],
    "banana": ["Tropical fruit crop", "Fertile soil", "High water", "Year-round"],
    "mango": ["Popular tropical fruit", "Loamy soil", "Moderate water", "Summer"],
    "grapes": ["Fruit used for fresh consumption", "Sandy loam", "Moderate water", "Varies"],
    "watermelon": ["Summer fruit crop", "Sandy loam", "Moderate water", "Summer"],
    "muskmelon": ["Sweet summer fruit", "Sandy loam", "Moderate water", "Summer"],
    "apple": ["Temperate fruit crop", "Loamy soil", "Moderate water", "Varies"],
    "orange": ["Vitamin C-rich citrus fruit", "Sandy loam", "Moderate water", "Varies"],
    "papaya": ["Tropical fruit crop", "Well-drained soil", "Moderate water", "Year-round"],
    "coconut": ["Tropical plantation crop", "Sandy soil", "High water", "Year-round"],
    "cotton": ["Commercial fibre crop", "Black soil", "Moderate water", "Kharif"],
    "jute": ["Natural fibre crop", "Alluvial soil", "High water", "Kharif"],
    "coffee": ["Commercial beverage crop", "Acidic soil", "Regular moisture", "Varies"]
}

# Image function
def get_image(crop):
    name = str(crop).strip().lower().replace(" ", "").replace("_", "")
    for ext in [".jpg", ".jpeg", ".png"]:
        path = IMAGE_DIR / (name + ext)
        if path.is_file():
            return str(path)
    return None

# Load files
try:
    scaler, model = load_models()
    df = load_data()
except Exception as e:
    st.error(f"Unable to load project files: {e}")
    st.stop()

# Application title
st.title("🌾 Smart Crop Prediction System")
st.write("Enter soil and weather conditions to get suitable crop recommendations.")

# Input form
with st.form("prediction_form"):
    c1, c2, c3 = st.columns(3)

    with c1:
        N = st.number_input("Nitrogen (N)", 0.0, 200.0, 50.0)
        P = st.number_input("Phosphorus (P)", 0.0, 200.0, 50.0)
        K = st.number_input("Potassium (K)", 0.0, 250.0, 50.0)

    with c2:
        temperature = st.number_input("Temperature (°C)", -10.0, 60.0, 25.0)
        humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)

    with c3:
        ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
        rainfall = st.number_input("Rainfall (mm)", 0.0, 5000.0, 100.0)

    submit = st.form_submit_button("Predict Suitable Crops")

# Prediction
if submit:
    try:
        data = pd.DataFrame(
            [[N, P, K, temperature, humidity, ph, rainfall]],
            columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
        )

        scaled_data = scaler.transform(data)
        cluster = int(model.predict(scaled_data)[0])

        crops = df[df["cluster"] == cluster]["Label"].value_counts()

        if crops.empty:
            st.warning("No crop recommendations found.")
        else:
            st.success(f"Prediction completed! Cluster: {cluster}")
            st.subheader("🌱 Recommended Crops")

            for crop, count in crops.items():
                details = crop_details.get(
                    str(crop).strip().lower(),
                    ["Information unavailable", "Not available", "Not available", "Not available"]
                )

                col1, col2 = st.columns([1, 2])

                with col1:
                    image = get_image(crop)
                    if image:
                        st.image(image, use_container_width=True)
                    else:
                        st.warning(f"Image not found: {crop}")

                with col2:
                    st.subheader(crop)
                    st.write(details[0])
                    st.write(f"**Soil:** {details[1]}")
                    st.write(f"**Water:** {details[2]}")
                    st.write(f"**Season:** {details[3]}")
                    st.caption(f"Matching dataset records: {count}")

                st.divider()

            st.subheader("📊 Crop Distribution")
            st.bar_chart(crops)

    except Exception as e:
        st.error(f"Prediction failed: {e}")

# Footer
st.caption("Smart Crop Prediction System | Machine Learning Project")
