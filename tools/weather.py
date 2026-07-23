def get_weather(city: str):
    city = city.strip().title()

    weather_data = {
        "Goa": "Sunny, 31°C",
        "Manali": "Cloudy, 18°C",
        "Delhi": "Hot, 38°C",
        "Mumbai": "Rainy, 29°C",
    }

    return weather_data.get(
        city,
        "Weather information unavailable."
    )