def get_flights(city: str):

    flights = {
        "Goa":
            "Flight: Delhi → Goa | ₹5200",

        "Manali":
            "Flight: Delhi → Chandigarh | ₹4500",

        "Mumbai":
            "Flight: Bangalore → Mumbai | ₹3200"
    }

    return flights.get(
        city,
        "Flight information unavailable."
    )