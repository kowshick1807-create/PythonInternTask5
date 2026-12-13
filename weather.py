import os
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    print("Error: Please set the OPENWEATHER_API_KEY environment variable.")
    exit()

city = input("Enter city name: ").strip()
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()

if response.status_code == 200:
    print(f"\n--- Weather in {city.title()} ---")
    print(f"Temperature : {data['main']['temp']}°C")
    print(f"Humidity    : {data['main']['humidity']}%")
    print(f"Condition   : {data['weather'][0]['description'].capitalize()}")
else:
    print("Error:", data.get("message", "Could not fetch weather."))