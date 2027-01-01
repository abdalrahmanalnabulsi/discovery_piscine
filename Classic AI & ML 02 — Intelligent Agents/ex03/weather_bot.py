import requests
import requests_cache
import sys
from retry_requests import retry
import openmeteo_requests


def is_weather_question(question: str) -> bool:
    keywords = ["weather", "temperature", "humidity", "wind", "cloud"]
    question_words = question.lower().split()
    for key in keywords:
        if key in question_words:
            return True

    return False


def extract_city(question: str) -> str | None:
    question_words = question.split()
    for word in question_words:
        if word.lower() == "in":
            city_index = question_words.index(word)+1
            city = question_words[city_index:]
            city = " ".join(city)
            city = city.rstrip("?")
            if not city:
                return None
            return city

    return None


def get_coordinates(city: str) -> tuple[float, float] | None:
    url_city = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json&utm_source=chatgpt.com"
    try:
        respons = requests.get(url_city)
        if respons.status_code == 200:
            data = respons.json()
            latitude_city = data["results"][0]["latitude"]
            longitude_city = data["results"][0]["longitude"]
            return latitude_city, longitude_city
        else:
            print(f"Status code: {respons.status_code}")
            print(respons.text)
            return None
    except KeyError:
        print("This city does not exist.")
        return None
    except IndexError:
        print("The list of results is empty.")
        return None
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
        return None
    except Exception as err:
        print(f"An error occurred: {err}")
        return None


def get_weather(latitude: float, longitude: float) -> tuple[float, float, float, float] | None:
    cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
    retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
    openmeteo = openmeteo_requests.Client(session = retry_session)
    
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "relative_humidity_2m", "cloud_cover", "wind_speed_10m"],
        "forecast_days": 1,
    }
    try:
        esponses = openmeteo.weather_api(url, params=params)
        # Process first location. Add a for-loop for multiple locations or weather models
        response = esponses[0]

        # Process current data. The order of variables needs to be the same as requested.
        current = response.Current()
        current_temperature_2m = current.Variables(0).Value()
        current_relative_humidity_2m = current.Variables(1).Value()
        current_cloud_cover = current.Variables(2).Value()
        current_wind_speed_10m = current.Variables(3).Value()
        return current_temperature_2m, current_relative_humidity_2m, current_cloud_cover, current_wind_speed_10m
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
        return None
    except Exception as err:
        print(f"An error occurred: {err}")
        return None

def format_response(temperature : float, humidity : float, cloud :float, wind :float, city :str )-> None :
    cloud_text =None
    if cloud == 0:
        cloud_text = "There are no clouds in the sky"
    elif cloud <= 50 :
        cloud_text = "There are a few clouds in the sky"
    else :
        cloud_text = "There are a lot of clouds in the sky"
    print(f"The current weather in {city} is a temperature of {round(temperature)} degrees (C), a humidity of {round(humidity)}%, {cloud_text} and a wind of {round(wind)}km/h.")
        



while True:
    question = input("Ask?: ")

    if question.lower().strip() == "exit":
        print("Goodbye!")
        break

    if not is_weather_question(question):
        print("This question is not related to weather.")
        continue

    city = extract_city(question)

    if city is None:
        print("Could not identify the city.")
        continue

    coordinates = get_coordinates(city)

    if coordinates is None:
        continue

    latitude, longitude = coordinates

    weather = get_weather(latitude, longitude)

    if weather is None:
        continue

    temperature, humidity, cloud, wind = weather

    format_response(temperature, humidity, cloud, wind, city)
