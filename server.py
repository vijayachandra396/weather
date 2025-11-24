from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)


@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/weather')
def get_weather():
    city = request.args.get('city', '').strip()
    print(f"Requested city: '{city}'")
    if not city:
        print("No city provided, using default.")
        city = "Kansas City"

    weather_data = get_current_weather(city)
    print(f"Weather API response: {weather_data}")

    # City is not found by API or API key issue
    if weather_data.get('cod') != 200:
        error_message = weather_data.get('message', 'City Not Found')
        print(f"Error: {error_message}")
        return render_template('city-not-found.html', error=error_message)

    return render_template(
        "weather.html",
        title=weather_data.get("name", city),
        status=weather_data["weather"][0]["description"].capitalize(),
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}"
    )


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)