# AI Weather Assistant

## Description

An AI-powered Weather Assistant built using LangGraph, LangChain, and Google Gemini.

The assistant automatically decides when to call a weather tool and provides natural-language responses using live weather data from Open-Meteo.

## Features

- LangGraph workflow
- Google Gemini
- Tool Calling
- Conversation Memory
- Weather API Integration
- Production Logging
- Environment Configuration
- Modular Architecture

## Tech Stack

- Python
- LangGraph
- LangChain
- Google Gemini
- Open-Meteo API
- Pydantic
- Requests

## Installation

git clone ...

cd weather-ai-agent

python -m venv .venv

pip install -r requirements.txt

## Configure environment

Create a .env file.

GEMINI_API_KEY=YOUR_API_KEY
MODEL_NAME=gemini-3.6-flash

## Run
python app.py

## Sample conversation
You:
What's the weather in London?

Assistant:
The current weather in London is...

Temperature...

Wind Speed...

## Architecture diagram

                User
                  │
                  ▼
              LangGraph
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
     Chatbot            ToolNode
                             │
                             ▼
                       Weather Tool
                             │
                             ▼
                       WeatherClient
                             │
                             ▼
                       Open-Meteo API

