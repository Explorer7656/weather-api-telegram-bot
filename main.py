import requests
from pandas import json_normalize
from typing import NamedTuple
import json


Coord = NamedTuple('Coord', [('latitude', float), ('longitude', float)])



class WeatherInformant:
    place: str
    coords: Coord
    language: str

    def __init__(self, place: str, language: str ):
        self.place = place
        self.language = language
        self.coords = self.geocode()
        self.data_current=self.get_current_weather()
        self.current_weather = self.reformat_current(self.data_current)
        self.data_forecast = self.get_weather_forcast()

    def geocode(self,  limit: int = 1) -> Coord:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={self.place}&count={limit}&language={self.language}"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        j = r.json()
        if j.get("results"):
            return Coord(float(j["results"][0]["latitude"]), float(j["results"][0]["longitude"]))
        raise ValueError("Place not found")



    def get_weather_forcast(self):
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.coords.latitude,
            "longitude": self.coords.longitude,
            "hourly": "temperature_2m",
            "timezone": "auto"
        }

        response = requests.get(url, params=params, timeout=10)
        data_forecast = response.json()
        with open(r'forecast.json', 'w') as f:
            json.dump(data_forecast, f, indent=3)
        return data_forecast

    def get_current_weather(self):
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.coords.latitude,
            "longitude": self.coords.longitude,
            "current_weather": True,
            "timezone": "auto"
        }

        response = requests.get(url, params=params, timeout=10)
        data_current = response.json()
        with open(r'current.json', 'w') as f:
            json.dump(data_current, f, indent=3)
        return data_current


    def reformat_current(self, data_current):
        with open(fr"C:\Users\HP\PycharmProjects\weather api tele\current_weather_codes\weather_code_{self.language}.json", "r", encoding="utf-8") as f:
            weather_code = json.load(f)
        with open(fr"C:\Users\HP\PycharmProjects\weather api tele\current_units_lang\current_units_{self.language}.json", 'r', encoding='utf-8') as z:
            unit_data= json.load(z)
        current_weather = {}
        current_weather['current_weather'] = data_current['current_weather']
        current_weather['current_weather_units'] = data_current['current_weather_units']
        current_weather['latitude'] = data_current['latitude']
        current_weather['longitude'] = data_current['longitude']

        if current_weather['current_weather']['is_day'] == 1:
            current_weather['current_weather']['weathercode'] = weather_code[str(current_weather['current_weather']['weathercode'])]['day']['description']
        else:
            current_weather['current_weather']['weathercode'] = weather_code[str(current_weather['current_weather']['weathercode'])]['night']['description']

            current_weather['current_weather_units']=unit_data
        return current_weather






weather_informant = WeatherInformant(place='Madrid', language='es')

data=weather_informant.data_current
print(data.keys())
print(data['current_weather'])


# Task 1: Make json with current weather and current weather units with description instead of weather code.
# task 2: Use google translate api to translate units wind direction (south, south-west, ect).
# task 3: clarify all units like interval?.
# task 4: repeat for forcast as well

# Task: 1.1: Isolate current weather and current weather units.
# task: 1.2: replace weather code with describtion from another json
# task: 1.3: Implement into class


# The workflow will be as such: english keys
# and values->english keys but language values->language keys language values

# 2.1: Translate values using current units lang jsons
# 2.2: Translate weather codes using current_weather_codes jsons
# 2.3: Translate unit keys using unit_keys_jsons


