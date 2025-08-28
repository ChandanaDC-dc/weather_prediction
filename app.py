from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "159a91cad8dd31271d165b9db5e38191"  # Your API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")

        if city:
            # --- Current Weather ---
            params = {"q": city, "appid": API_KEY, "units": "metric"}
            response = requests.get(BASE_URL, params=params)

            if response.status_code == 200:
                data = response.json()
                weather_data = {
                    "city": data["name"],
                    "temperature": data["main"]["temp"],
                    "humidity": data["main"]["humidity"],
                    "description": data["weather"][0]["description"].title(),
                    "icon": data["weather"][0]["icon"]
                }

                # --- 5 Day Forecast ---
                forecast_response = requests.get(FORECAST_URL, params=params)
                if forecast_response.status_code == 200:
                    forecast_json = forecast_response.json()
                    forecast_data = []

                    # Take 1 forecast per day at 12:00
                    for item in forecast_json["list"]:
                        if "12:00:00" in item["dt_txt"]:
                            forecast_data.append({
                                "date": item["dt_txt"].split(" ")[0],
                                "temp": item["main"]["temp"],
                                "description": item["weather"][0]["description"].title(),
                                "icon": item["weather"][0]["icon"]
                            })

            else:
                error = "❌ City not found! Please try again."

    return render_template("index.html", weather=weather_data, forecast=forecast_data, error=error)

if __name__ == "__main__":
    app.run(debug=True)
