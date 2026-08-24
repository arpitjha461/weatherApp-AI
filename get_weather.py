def get_weather(city: str) -> dict:
    # normally this calls a real weather API
    return {"city": city, "temp": 31, "condition": "light rain", "humidity": 78}