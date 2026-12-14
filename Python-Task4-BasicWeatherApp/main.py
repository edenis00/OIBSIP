import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('API_KEY')
if not API_KEY:
    raise ValueError("API key is missing. Check your .env file.")

def weather_app():
    while True:
        try:
            city = input("Enter a city name or ZIP code \n").strip()
            if not city:
                raise ValueError("City name or ZIP code cannot be empty.")
            
            print("Looking up weather data........")
            result = get_weather_data(city)
            print(result)
            break
        except ValueError as e:
            print(e)


def get_weather_data(city):
    try:   
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(url, params=params, timeout=3)
        response.raise_for_status()
        data = response.json()
        
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]
        
        result = (
            f"Weather in {data['name']}:\n"
            f"Temperature: {temperature}°C, {fahrenheit_conversion(temperature)}°F\n"
            f"Humidity: {humidity}%\n"
            f"Description: {weather_description}\n"
            f"Wind Speed: {wind_speed} m/s\n"
        )
        
        return result
    
    except requests.exceptions.HTTPError as e:

        if e.response.status_code == 404:
            return "City not found. Please check the city name."
        elif e.response.status_code == 401:
            return "Invalid API key."
        else:
            return f"HTTP error occurred: {e}"
    
    except requests.exceptions.Timeout:
        return "Request timed out. Please try again."

    except requests.exceptions.ConnectionError:
        return "Unable to connect. Check your internet connection."

def fahrenheit_conversion(celsius):
    return (celsius * 9/5) + 32

weather_app()