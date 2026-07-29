"""
Loads environment variables from a .env file and exposes
application-wide configuration values.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_env_variable(var_name: str) -> str:
    """
    Return the value of an environment variable
    
    Raises:
        valueError: If the environment variable is missing
    """
    
    value = os.getenv(var_name)
    if value is None or value.strip() == "":
        raise ValueError(f"Missing required environment variable: {var_name}")
    return value

# -----------------------------
# Application Configuration
# -----------------------------

GEMINI_API_KEY: str = get_env_variable("GEMINI_API_KEY")

MODEL_NAME: str = os.getenv(
    "MODEL_NAME",
    "gemini-3.6-flash"
)

WEATHER_BASE_URL: str = os.getenv(
    "WEATHER_BASE_URL",
    "https://api.open-meteo.com/v1"
)

LOG_LEVEL: str = os.getenv(
    "LOG_LEVEL",
    "INFO"
)