import openmeteo_requests
import requests
import requests_cache
import sys
from retry_requests import retry


city = input("Location?:")
url_city=f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json&utm_source=chatgpt.com"
try:
    respons = requests.get(url_city)
    if respons.status_code == 200:
       data = respons.json()
       latitude_city = data["results"][0]["latitude"]
       longitude_city = data["results"][0]["longitude"]
    else:
        print(f"Status code: {respons.status_code}")
        print(respons.text)
        sys.exit(1)
except KeyError :
    print("This city does not exist.")
    sys.exit(1)
except IndexError :
    print("The list of results is empty.")
    sys.exit(1)
except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")
    sys.exit(1)
except Exception as err:
    print(f"An error occurred: {err}")
    sys.exit(1)



# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)


url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": latitude_city,
	"longitude": longitude_city,
	"current": ["temperature_2m", "relative_humidity_2m", "cloud_cover", "wind_speed_10m"],
	"forecast_days": 1,
}
try:
    esponses = openmeteo.weather_api(url, params = params)
    # Process first location. Add a for-loop for multiple locations or weather models
    response = esponses[0]

    # Process current data. The order of variables needs to be the same as requested.
    current = response.Current()
    current_temperature_2m = current.Variables(0).Value()
    current_relative_humidity_2m = current.Variables(1).Value()
    current_cloud_cover = current.Variables(2).Value()
    current_wind_speed_10m = current.Variables(3).Value()
except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")
    sys.exit(1)
except Exception as err:
    print(f"An error occurred: {err}")
    sys.exit(1)


print(f"The current weather in {city} is:")
print(f"- temperature(C): {round(current_temperature_2m,2)}")
print(f"- humidity: {current_relative_humidity_2m}%")
print(f"- cloud: {current_cloud_cover}%")
print(f"- wind: {current_wind_speed_10m}km/h")
