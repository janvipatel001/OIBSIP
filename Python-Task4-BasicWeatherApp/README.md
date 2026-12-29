# Basic Weather App

A beginner-level Python project developed for the Oasis Infobyte SIP Internship.

## Features
- Enter any city name to check its weather.
- Displays current temperature in Celsius.
- Shows feels-like temperature.
- Displays weather conditions.
- Shows humidity and wind speed.
- Handles invalid city names and API errors.

## Technologies Used
- Python
- Requests
- OpenWeatherMap API
- Python-dotenv

## Requirements
Install the required libraries using:

pip install -r requirements.txt

## How to Run
1. Get an API key from OpenWeatherMap.
2. Create a `.env` file in the project folder.
3. Add your API key:

OPENWEATHER_API_KEY=your_api_key_here

4. Run the application:

python main.py

5. Enter a city name to view its weather.

## Security
The API key is stored in the `.env` file and is excluded from GitHub using `.gitignore`.

## Screenshot
See `weather_app_screenshot.png` for the application output.
