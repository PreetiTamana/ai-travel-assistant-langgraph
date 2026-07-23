def get_hotels(city: str):
    city = city.strip().title()

    hotels = {
        "Goa": "Hotel: Taj Fort Aguada | ₹4500/night",
        "Manali": "Hotel: Snow Valley Resort | ₹3500/night",
        "Mumbai": "Hotel: The Orchid | ₹5000/night",
        "Delhi": "Hotel: The Lalit | ₹5500/night"
    }

    return hotels.get(
        city,
        "Hotel information unavailable."
    )