from langchain_core.tools import tool

from logger import logger
from utils.weather_client import WeatherClient

weather_client = WeatherClient()


@tool
def get_weather(city: str) -> str:
    """
    Get the current weather for a city.

    Args:
        city: Name of the city.

    Returns:
        A formatted weather report.
    """

    try:
        logger.info("Weather tool called for city: %s", city)

        weather = weather_client.get_current_weather(city)

        return (
            f"Current weather in {weather.city}:\n"
            f"Temperature: {weather.temperature}°C\n"
            f"Wind Speed: {weather.wind_speed} km/h"
        )

    except Exception as e:
        logger.exception("Weather tool failed")

        return f"Unable to fetch weather information: {e}"