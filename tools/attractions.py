def get_attractions(city: str):
    city = city.strip().title()

    attractions = {
        "Goa": "Baga Beach, Fort Aguada, Dudhsagar Falls",
        "Manali": "Solang Valley, Hidimba Temple",
        "Mumbai": "Gateway of India, Marine Drive",
        "Delhi": "Red Fort, India Gate, Qutub Minar"
    }

    return attractions.get(
        city,
        "Attraction information unavailable."
    )