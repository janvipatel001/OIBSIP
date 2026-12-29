
import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    if not API_KEY:
        print("API key not found. Please check your .env file.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            print("\n========== WEATHER REPORT ==========")
            print("City:", data["name"])
            print("Country:", data["sys"]["country"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Feels Like:", data["main"]["feels_like"], "°C")
            print("Weather:", data["weather"][0]["description"].title())
            print("Humidity:", data["main"]["humidity"], "%")
            print("Wind Speed:", data["wind"]["speed"], "m/s")
            print("===================================")

        elif response.status_code == 404:
            print("City not found! Please enter a valid city name.")

        elif response.status_code == 401:
            print("API key is invalid or not activated yet.")

        else:
            print("Something went wrong:", data.get("message", "Unknown error"))

    except requests.exceptions.RequestException:
        print("Unable to connect. Please check your internet connection.")


print("===================================")
print("       BASIC WEATHER APP")
print("===================================")

city = input("Enter city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a city name.")
    
