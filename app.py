import streamlit as st
import pickle

model = pickle.load(open("model.pkl","rb"))

st.title("Electricity Consumption Predictor")

temp = st.number_input("Temperature")
people = st.number_input("Number of people")
hour = st.number_input("Hour")
ac = st.selectbox("AC on?", [0,1])

if st.button("Predict"):
    pred = model.predict([[temp, people, hour, ac]])
    st.success(f"Predicted consumption: {pred[0]:.2f} kWh")