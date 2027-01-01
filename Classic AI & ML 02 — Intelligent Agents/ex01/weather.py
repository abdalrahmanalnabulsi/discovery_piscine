import openmeteo_requests
import requests
import requests_cache
import sys
from retry_requests import retry


# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
try:
    latitude_input = float(input("Latitude?:"))
    longitude_input = float(input("Longitude?:"))
except ValueError :
    print("The input must be number")
    sys.exit(1)

if latitude_input < -90 or latitude_input > 90 :
    print("Latitude coordinates must be between -90 and 90.")
    sys.exit(1)

if longitude_input < -180 or longitude_input > 180 :
    print("longitude coordinates must be between -180 and 180.")
    sys.exit(1)

url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": latitude_input,
	"longitude": longitude_input,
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
except requests.exceptions.Timeout:
    print("The request timed out.")
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print("Failed to connect (check your internet or the URL).")
    sys.exit(1)
except requests.exceptions.HTTPError as err:
    print(f"HTTP error occurred: {err}")
    sys.exit(1)
except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")
    sys.exit(1)
except Exception as err:
    print(f"An error occurred: {err}")
    sys.exit(1)


print("The current weather for this location is:")
print(f"- temperature(C): {round(current_temperature_2m,2)}")
print(f"- humidity: {current_relative_humidity_2m}%")
print(f"- cloud: {current_cloud_cover}%")
print(f"- wind: {current_wind_speed_10m}km/h")
