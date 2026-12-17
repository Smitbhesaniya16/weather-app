import streamlit as st
import requests
import dotenv import load_dotenv    

st.set_page_config(page_title="Weather App", page_icon="🌥️", layout="wide")

API_KEY = '1c8b7de43bb6c1946a39128afea73be2'
st.title("Weather App ☁️")
st.write("Welcome to the Weather App! This app allows you to check the current weather conditions for any city")

city = st.text_input("Enter a city name:")

API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button("Fetch Weather")):
 
    responce = requests.get(API_URL)
    if(responce.status_code == 200):
        st.success('Weather data fetched successfully!')
        data = responce.json()
        print(data)
        # st.write(data)

    # fetch the weather details in variable

        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']


        st.subheader(f'Weather for {name}, {country}')


        col1, col2, = st.columns(2) 
        col3, col4 = st.columns(2)
        col1.metric('Temperature',f'🌡️{temperature}°C  ') # display temperature in metric format
        col2.metric('Humidity',f'💧{humidity}%') 
        col3.metric('Wind Speed',f'💨{wind_speed}m/s') 
        col4.metric('Weather',f'☁️{weather}')

else:
    st.error('invalid city name.')