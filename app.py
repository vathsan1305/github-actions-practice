# weather_app.py
def get_weather(city):
    """Return mock temperature data for a city."""
    data = {
        "Chennai": 34,
        "Bangalore": 28,
        "Delhi": 30,
        "Mumbai": 32,
        "Kolkata": 31
    }
    return data.get(city, "City not found")

if __name__ == "__main__":
    city = input("Enter city name: ")
    print(f"Temperature in {city}: {get_weather(city)}°C")
