import joblib
import numpy as np

# load trained model
model = joblib.load("model/solar_model.pkl")


def predict_power(temperature, humidity, sunlight, cloud, season):

    # season encoding
    monsoon = 1 if season == "Monsoon" else 0
    summer = 1 if season == "Summer" else 0
    winter = 1 if season == "Winter" else 0

    # create feature array
    features = np.array([[temperature,
                          humidity,
                          sunlight,
                          cloud,
                          monsoon,
                          summer,
                          winter]])

    prediction = model.predict(features)

    return prediction[0]