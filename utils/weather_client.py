"""
Weather client for interacting with the Open-Meteo APIs.
"""

from typing import Tuple

import requests
from pydantic import BaseModel

from config import WEATHER_BASE_URL
from logger import logger


class WeatherResponse(BaseModel):
    city: str
    temperature: float
    wind_speed: float


class WeatherClient:
    """
    Client responsible for communicating with the Open-Meteo APIs.
    """

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

    def __init__(self) -> None:
        self.session = requests.Session()

    def get_coordinates(self, city: str) -> Tuple[float, float]:
        """
        Convert a city name into latitude and longitude.
        """

        try:
            logger.info("Searching coordinates for city: %s", city)

            response = self.session.get(
                self.GEOCODING_URL,
                params={
                    "name": city,
                    "count": 1
                },
                timeout=10
            )

            # Raises HTTPError for 4xx/5xx responses
            response.raise_for_status()

            data = response.json()

            if "results" not in data or not data["results"]:
                logger.warning("City not found: %s", city)
                raise ValueError(f"City '{city}' not found.")

            location = data["results"][0]

            latitude = location["latitude"]
            longitude = location["longitude"]

            logger.info(
                "Coordinates found for %s -> (%s, %s)",
                city,
                latitude,
                longitude
            )

            return latitude, longitude

        except requests.Timeout:
            logger.exception("Geocoding API timed out.")
            raise RuntimeError("Geocoding service timed out.")

        except requests.ConnectionError:
            logger.exception("Unable to connect to Geocoding API.")
            raise RuntimeError("Unable to connect to Geocoding service.")

        except requests.HTTPError as e:
            logger.exception("HTTP error while fetching coordinates.")
            raise RuntimeError("Geocoding service returned an error.") from e

        except requests.RequestException as e:
            logger.exception("Unexpected request error.")
            raise RuntimeError("Unexpected error while contacting geocoding service.") from e

    def get_current_weather(self, city: str) -> WeatherResponse:
        """
        Fetch current weather for a city.
        """

        try:
            latitude, longitude = self.get_coordinates(city)

            logger.info("Fetching weather for city: %s", city)

            response = self.session.get(
                f"{WEATHER_BASE_URL}/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,wind_speed_10m"
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            if "current" not in data:
                logger.error("Current weather data missing.")
                raise RuntimeError("Weather data unavailable.")

            current = data["current"]

            weather = WeatherResponse(
                city=city,
                temperature=current["temperature_2m"],
                wind_speed=current["wind_speed_10m"]
            )

            logger.info("Weather fetched successfully for %s", city)

            return weather

        except ValueError:
            # Re-raise city validation errors unchanged.
            raise

        except requests.Timeout:
            logger.exception("Weather API timed out.")
            raise RuntimeError("Weather service timed out.")

        except requests.ConnectionError:
            logger.exception("Unable to connect to Weather API.")
            raise RuntimeError("Unable to connect to weather service.")

        except requests.HTTPError as e:
            logger.exception("Weather API returned an HTTP error.")
            raise RuntimeError("Weather service returned an error.") from e

        except requests.RequestException as e:
            logger.exception("Unexpected request exception.")
            raise RuntimeError("Unexpected weather service error.") from e