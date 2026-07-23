def get_restaurants(city: str):
    city = city.strip().title()

    restaurants = {
        "Goa": "Britto's, Fisherman's Wharf",
        "Manali": "Johnson's Cafe, Cafe 1947",
        "Mumbai": "Leopold Cafe, Bademiya",
        "Delhi": "Indian Accent, Karim's"
    }

    return restaurants.get(
        city,
        "Restaurant information unavailable."
    )