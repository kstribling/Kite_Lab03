import streamlit as st
import requests
import matplotlib.pyplot as plt

def Weather_Page():
    st.title("Weather App")
    st.write("Check the current weather for any city!")

    # User input
    city = st.text_input("Enter a city name:", "Atlanta")

    api_key = "c4845ede15da045c5798fad3028014bf"

    # ---------------- Current Weather ----------------
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            weather_desc = data['weather'][0]['description']
            st.write(f"Temperature: {temp}°C")
            st.write(f"Weather: {weather_desc}")
        else:
            st.warning("City not found. Please enter a valid city.")
            return  # stop if city invalid
    except Exception as e:
        st.error(f"Error fetching current weather: {e}")
        return

    # ---------------- User Choice ----------------
    option = st.selectbox("Choose data to display:", ["Temperature", "Weather Description"])
    if option == "Temperature":
        st.write(f"Temperature in {city}: {temp}°C")
    else:
        st.write(f"Weather in {city}: {weather_desc}")

    # ---------------- 5-Day Forecast Chart ----------------
    try:
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        forecast_response = requests.get(forecast_url)
        forecast_data = forecast_response.json()

        if forecast_response.status_code == 200 and "list" in forecast_data:
            dates = []
            temps = []

            for item in forecast_data['list']:
                date_text = item['dt_txt'].split()[0]  # get date only
                temp_forecast = item['main']['temp']

                if date_text not in dates:
                    dates.append(date_text)
                    temps.append(temp_forecast)
                else:
                    index = dates.index(date_text)
                    temps[index] = (temps[index] + temp_forecast) / 2  # daily average

            plt.figure(figsize=(8,4))
            plt.plot(dates, temps, marker='o', linestyle='-', color='orange')
            plt.title(f"5-Day Temperature Forecast for {city}")
            plt.xlabel("Date")
            plt.ylabel("Temperature (°C)")
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(plt)
        else:
            st.warning("Could not fetch forecast data. Please try again.")
    except Exception as e:
        st.error(f"Error fetching forecast data: {e}")
