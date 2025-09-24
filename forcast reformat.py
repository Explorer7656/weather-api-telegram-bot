import json


with open("weather_code_en.json", "r", encoding="utf-8") as f:
    weather_code = json.load(f)

with open("forecast.json", "r", encoding="utf-8") as f:
    forecast = json.load(f)



print()