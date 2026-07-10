import streamlit as st
import joblib
model=joblib.load('linear_regression_model.pkl')

st.set_page_config(page_title="House Price Prediction", page_icon=":house:", layout="wide")
st.title("House Price Prediction")
st.write("This app predicts the price of a house based on its features.")

Size_sqft = st.number_input("Size (in square feet)", min_value=100, max_value=10000, step=10)
Bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, step=1)
Bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=10, step=1)
Age_years = st.number_input("Age of the House (in years)", min_value=0)
Distance_city_km = st.number_input("Distance to City Center (in km)", min_value=0)
Floors=st.number_input("Number of Floors", min_value=1)

if st.button("Predict Price"):
    input_data = [[Size_sqft, Bedrooms, Bathrooms, Age_years, Distance_city_km, Floors]]
    prediction = model.predict(input_data)[0]
    st.success(f"The predicted price of the house is: ${prediction:,.2f}")