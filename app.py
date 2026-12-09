
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("forest_cover_model.pkl")
features = joblib.load("forest_cover_features.pkl")

st.title("Forest Cover Type Prediction")
st.write("Predict the forest cover type using environmental features.")

st.subheader("Enter Environmental Details")

input_data = {}

for feature in features:
    if feature.startswith("Wilderness_Area") or feature.startswith("Soil_Type"):
        continue

    input_data[feature] = st.number_input(
        feature,
        value=0,
        step=1
    )

st.subheader("Select Wilderness Area")

wilderness = st.selectbox(
    "Wilderness Area",
    [f"Wilderness_Area{i}" for i in range(1, 5)]
)

st.subheader("Select Soil Type")

soil_types = [
    feature for feature in features
    if feature.startswith("Soil_Type")
]

soil = st.selectbox("Soil Type", soil_types)

for feature in features:
    if feature.startswith("Wilderness_Area") or feature.startswith("Soil_Type"):
        input_data[feature] = 0

input_data[wilderness] = 1
input_data[soil] = 1

if st.button("Predict Cover Type"):

    input_df = pd.DataFrame([input_data])[features]

    prediction = model.predict(input_df)[0]

    cover_names = {
        1: "Spruce/Fir",
        2: "Lodgepole Pine",
        3: "Ponderosa Pine",
        4: "Cottonwood/Willow",
        5: "Aspen",
        6: "Douglas-fir",
        7: "Krummholz"
    }

    st.success(f"Predicted Cover Type: {cover_names[prediction]}")
