from utils.weather_client import WeatherClient

client = WeatherClient()

try:
    weather = client.get_current_weather("Hyderabad")

    print(weather)

except ValueError as e:
    print(f"Input Error: {e}")

except RuntimeError as e:
    print(f"Service Error: {e}")

except Exception as e:
    print(f"Unexpected Error: {e}")