import requests
import streamlit as st
from database import create_table, insert_weather, fetch_history

st.set_page_config(page_title="Weather Forecast App", page_icon="☁️", layout="centered")

st.title("☁️ Real-Time Weather Forecast App with Database")
st.write("Fetch and store weather details for any city worldwide.")

# Initialize DB table
create_table()

# Input
city = st.text_input("Enter city name:", "Pune")

def get_weather(city_name):
    api_key = "8de940d7bc0e07550a328e64fbf50bc4"  # <-- Your API Key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

if st.button("Get Weather"):
    data = get_weather(city)
    if data:
        st.success(f"Weather data for {city.title()} fetched successfully!")

        temp = data['main']['temp']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind'].get('speed', 0)
        description = data['weather'][0]['description'].title()

        # Save to DB
        insert_weather(city, temp, humidity, pressure, wind_speed, description)

        # Display metrics
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Temperature (°C)", f"{temp}°C")
            st.metric("Humidity (%)", f"{humidity}%")
        with col2:
            st.metric("Pressure (hPa)", f"{pressure}")
            st.metric("Wind Speed (m/s)", f"{wind_speed}")

        st.write("### 🌤 Weather Description:")
        st.write(description)
        icon_code = data['weather'][0]['icon']
        st.image(f"https://openweathermap.org/img/wn/{icon_code}@2x.png", width=100)

    else:
        st.error("City not found or API request failed.")

st.markdown("---")
st.write("### 📋 Recent Searches:")
history = fetch_history(limit=20)
if history:
    st.table([
        {"City": h[0], "Temp (°C)": h[1], "Humidity (%)": h[2], 
         "Description": h[3], "DateTime": h[4]} for h in history
    ])
else:
    st.info("No recent searches found.")

st.caption("Built for Nilesh | OpenWeatherMap API | SQLite DB")
