from tools import get_weather

result = get_weather.invoke({
    "city":"Hyderabad"
})

print(result)