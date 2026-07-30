import os
import requests

from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("OPENWEATHER_API_KEY")



DESTINATION_COORDINATES = {

    "Hunza": {
        "lat": 36.3167,
        "lon": 74.6500
    },

    "Skardu": {
        "lat": 35.2971,
        "lon": 75.6333
    },

    "Murree": {
        "lat": 33.9070,
        "lon": 73.3943
    },

    "Naran": {
        "lat": 34.9096,
        "lon": 73.6501
    },

    "Kaghan": {
        "lat": 34.7936,
        "lon": 73.4900
    },

    "Swat": {
        "lat": 35.2227,
        "lon": 72.4258
    },

    "Fairy Meadows": {
        "lat": 35.4200,
        "lon": 74.6000
    },

    "Chitral": {
        "lat": 35.8518,
        "lon": 71.7864
    },

    "Neelum Valley": {
        "lat": 34.5850,
        "lon": 73.9070
    },

    "Islamabad": {
        "lat": 33.6844,
        "lon": 73.0479
    },

    "Lahore": {
        "lat": 31.5204,
        "lon": 74.3587
    },

    "Karachi": {
        "lat": 24.8607,
        "lon": 67.0011
    },

    "Gwadar": {
        "lat": 25.1264,
        "lon": 62.3225
    },

    "Taxila": {
        "lat": 33.7450,
        "lon": 72.7870
    },

    "Mohenjo Daro": {
        "lat": 27.3290,
        "lon": 68.1380
    }

}



def get_weather(city):


    url = "https://api.openweathermap.org/data/2.5/weather"


    try:


        if city in DESTINATION_COORDINATES:


            params = {

                "lat": DESTINATION_COORDINATES[city]["lat"],

                "lon": DESTINATION_COORDINATES[city]["lon"],

                "appid": API_KEY,

                "units": "metric"

            }


            response = requests.get(

                url,

                params=params,

                timeout=10

            )


            data = response.json()



        else:


            params = {

                "q": city + ",PK",

                "appid": API_KEY,

                "units": "metric"

            }


            response = requests.get(

                url,

                params=params,

                timeout=10

            )


            data = response.json()



        if response.status_code != 200:

            print(data)

            return None



        weather = {


            "city": data["name"],


            "temperature": data["main"]["temp"],


            "humidity": data["main"]["humidity"],


            "description": data["weather"][0]["description"],


            "icon": data["weather"][0]["icon"]

        }



        return weather



    except Exception as e:


        print("Weather Error:", e)

        return None