import json
from urllib.request import urlopen

def get_weather(latitude, longitude):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current_weather=true"
    )

    response = urlopen(url)
    data = json.loads(response.read())

    weather = data["current_weather"]

    print("\n--- Weather Report ---")
    print(f"Temperature: {weather['temperature']}°C")
    print(f"Wind Speed: {weather['windspeed']} km/h")
    print(f"Weather Code: {weather['weathercode']}")
    print(f"Time: {weather['time']}")

# Example: Murang'a, Kenya
lat = -0.7167
lon = 37.1500

get_weather(lat, lon)