from django.shortcuts import render
import requests

def home(request):
    weather_data = None
    if request.method == "POST":
        city = request.POST.get("city")
        # Get coordinates
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
        geo_response = requests.get(geo_url).json()
        if "results" in geo_response:
            lat = geo_response["results"][0]["latitude"]
            lon = geo_response["results"][0]["longitude"]
            location = geo_response["results"][0]["name"]

            # Get weather
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            weather_response = requests.get(weather_url).json()
            current_weather = weather_response.get("current_weather", {})
            weather_data = {
                "city": location,
                "temperature": current_weather.get("temperature"),
                "windspeed": current_weather.get("windspeed"),
            }
    return render(request, "index.html", {"weather": weather_data})
