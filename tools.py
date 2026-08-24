import requests
import os


def get_weather(city:str)-> dict:
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
    response = requests.get(url) 
    data = response.json()
    
    return {
        city: city,
        "temp_c": data["current"]["temp_c"],
        "condition": data["current"]["condition"]["text"]
    }
    
# Tool schema — describes the function to the LLM
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"}
                },
                "required": ["city"]
            }
        }
    }
]