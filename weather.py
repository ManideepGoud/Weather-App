import requests

def get_weather(city, api_key):
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": "451ede1d4185d56db7acb0e2254eb03b",
        "units": "metric"
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    if data["cod"] == 200:
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]
        
        print("\n" + "="*40)
        print(f"  Weather in {city_name}, {country}")
        print("="*40)
        print(f"  Temperature  : {temp}°C (Feels like {feels_like}°C)")
        print(f"  Condition    : {condition.capitalize()}")
        print(f"  Humidity     : {humidity}%")
        print(f"  Wind Speed   : {wind_speed} m/s")
        print("="*40 + "\n")
    else:
        print(f"\n  City not found! Please check the name.\n")

def main():
    api_key = "451ede1d4185d56db7acb0e2254eb03b"
    
    print("\n  Weather App")
    print("  Type 'quit' to exit\n")
    
    while True:
        city = input("  Enter city name: ").strip()
        if city.lower() == "quit":
            print("  Goodbye!")
            break
        if city:
            get_weather(city, api_key)

if __name__ == "__main__":
    main()