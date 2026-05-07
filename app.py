import streamlit as st
import pickle
import pandas as pd

df = pd.read_csv('clean_data2.csv')
model = pickle.load(open('LinearModel1.pkl','rb'))

st.title('House Price Prediction')

Location = st.selectbox('Select the location', df['location'].unique())
NoOfRooms = st.number_input('Select number of rooms', min_value = 1 , max_value = 16 , step =1)
sqft = st.number_input('Enter the Square feet area',min_value=300)
bathroom = st.number_input('Enter the number of bathrooms', min_value=1 , max_value = 16 , step = 1)

if st.button('Predict'):
    input_values = pd.DataFrame([[Location,NoOfRooms,sqft,bathroom]],columns=['location','bhk','total_sqft','bath'])
    prediction = model.predict(input_values)

    st.success(f"Estimated Price : ₹ {round(prediction[0],2):,.2f}")

