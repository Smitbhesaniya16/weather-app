import os

import requests
import streamlit as st
from dotenv import load_dotenv
from streamlit.errors import StreamlitSecretNotFoundError

load_dotenv()

st.set_page_config(page_title="Weather App", page_icon="🌥️", layout="wide")

API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets["OPENWEATHER_API_KEY"]
    except (KeyError, StreamlitSecretNotFoundError):
        API_KEY = None

st.title("Weather App ☁️")
st.write(
    "Welcome to the Weather App! "
    "Check the current weather conditions for any city."
)

city = st.text_input("Enter a city name:")

if st.button("Fetch Weather"):
    if not city.strip():
        st.error("Please enter a city name.")
    elif not API_KEY:
        st.error("Set OPENWEATHER_API_KEY in your .env file or Streamlit secrets.")
    else:
        api_url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?q={city.strip()}&appid={API_KEY}&units=metric"
        )

        try:
            response = requests.get(api_url, timeout=10)
        except requests.RequestException:
            st.error("Unable to connect to the weather service.")
        else:
            if response.status_code != 200:
                st.error("Invalid city name or weather service error.")
            else:
                data = response.json()
                st.success("Weather data fetched successfully!")

                temperature = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                wind_speed = data["wind"]["speed"]
                weather = data["weather"][0]["main"]
                name = data["name"]
                country = data["sys"]["country"]

                st.subheader(f"Weather for {name}, {country}")

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Temperature", f"🌡️ {temperature}°C")
                col2.metric("Humidity", f"💧 {humidity}%")
                col3.metric("Wind Speed", f"💨 {wind_speed} m/s")
                col4.metric("Weather", f"☁️ {weather}")
