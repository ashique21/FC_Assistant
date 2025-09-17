import requests
import config  

def get_weather(city):
    """Fetch weather details for a given city."""
    api_key = config.OPENWEATHER_API_KEY
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            return f"The current temperature in {city} is {temp}°C with {description}."
        else:
            return "Sorry, I couldn't find weather details for that location."
    except Exception as e:
        return "There was an error fetching the weather data."
