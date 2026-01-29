import requests
#this already installed in cmd 
API_URL = "https://api.open-meteo.com/v1/forecast"

def get_weather(city, latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print("Error calling API:", e)
        return

    if "current_weather" not in data:
        print("Invalid API response")
        return

    weather = data["current_weather"]

    print("\n=== CURRENT WEATHER ===")
    print(f"City        : {city}")
    print(f"Temperature : {weather['temperature']} °C")
    print(f"Wind Speed  : {weather['windspeed']} km/h")
    print(f"Time        : {weather['time']}")

def main():
    print("=== WEATHER API CLIENT ===")

    city = input("Enter city name: ").strip()

    try:
        lat = float(input("Enter latitude: ").strip())
        lon = float(input("Enter longitude: ").strip())
    except ValueError:
        print("Latitude and longitude must be numbers.")
        return

    get_weather(city, lat, lon)

if __name__ == "__main__":
    main()
