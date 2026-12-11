
import json
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Egypt Property Price Estimator", page_icon="🏠")

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()
opt = json.load(open("options.json"))

st.title("🏠 Egypt Property Price Estimator")

property_type = st.selectbox("Property type", opt["property_types"],
                             index=opt["property_types"].index("Apartment"))
region = st.selectbox("Region", opt["regions"],
                      index=opt["regions"].index("Cairo"))
city = st.selectbox("City", opt["cities"],
                    index=opt["cities"].index("New Cairo City"))
size = st.number_input("Size (m²)", min_value=10, max_value=3000, value=150)
bedrooms = st.slider("Bedrooms", 0, 7, 3)
bathrooms = st.slider("Bathrooms", 0, 7, 2)
amenity_rank = st.slider("Amenities level", 0, 18, 7)

if st.button("Estimate price"):
    row = pd.DataFrame([{
        "property_type": property_type,
        "region": region,
        "city": city,
        "size": size,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "distance_to_center_km": opt["city_distance"].get(city, opt["default_distance"]),
        "amenity_rank": amenity_rank,
    }])
    price = model.predict(row)[0]
    st.success(f"Expected price: {price:,.0f} EGP")
