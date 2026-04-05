from flask import Flask, render_template, request
from utils.predict import predict_power

app = Flask(__name__)

TEMP_MIN, TEMP_MAX = 15, 45
HUM_MIN, HUM_MAX = 20, 95
SUN_MIN, SUN_MAX = 2, 12
CLOUD_MIN, CLOUD_MAX = 0, 100


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        temperature = float(request.form["temperature"])
        humidity = float(request.form["humidity"])
        sunlight = float(request.form["sunlight"])
        cloud = float(request.form["cloud"])
        season = request.form["season"]

        if not (TEMP_MIN <= temperature <= TEMP_MAX):
            return render_template("index.html",
                                   prediction="Temperature out of allowed range")

        if not (HUM_MIN <= humidity <= HUM_MAX):
            return render_template("index.html",
                                   prediction="Humidity out of allowed range")

        if not (SUN_MIN <= sunlight <= SUN_MAX):
            return render_template("index.html",
                                   prediction="Sunlight hours out of range")

        if not (CLOUD_MIN <= cloud <= CLOUD_MAX):
            return render_template("index.html",
                                   prediction="Cloud coverage out of range")

        result = predict_power(
            temperature,
            humidity,
            sunlight,
            cloud,
            season
        )

        return render_template(
            "index.html",
            prediction=round(result,2)
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction=f"Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)