from flask import Flask, render_template, request, redirect
from model import Weather
import datetime
import requests

app = Flask(__name__)


@app.route("/", methods=["POST", "GET"])
def index():
    if request.method == "POST":
        q = request.form["city"]
        appid = "b873ee26f5bc18dbde5a29cd7f8491c9"
        units = "metric"
        try:
            res = requests.get(
                f"https://api.openweathermap.org/data/2.5/weather?q={q}&appid={appid}&units={units}").json()
            temp = res["main"]["temp"]
            windspeed = res["wind"]["speed"]
            humidity=res["main"]["humidity"]
            city = q
            date = datetime.datetime.now()
            Weather.create(city=city, date=date, temp=temp, windspeed=windspeed,humidity=humidity)

        except KeyError:
            erorr = "city not found !"
            return render_template("index.html", erorr=erorr)
        return render_template("index.html", res=res, date=date)
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
