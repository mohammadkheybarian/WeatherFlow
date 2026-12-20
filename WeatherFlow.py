import requests 
from flask import Flask,request,render_template
app = Flask(__name__)

@app.route("/",methods = ["POST","GET"])
def show_weather():
    weather = None
    error = None
    if request.method == "POST":
        city = request.form.get("city")
        if not city or not city.strip():
            error = "Please enter a city name"
        elif not city.replace(" ", "").isalpha() or not city.isascii():
            error = "Please enter English letters only"
        else:
            r = "https://api.weatherapi.com/v1/current.json"
            params = {"key" : "WRITE YOUR API HERE","q" : city}
            response = requests.get(r,params=params)
            print(response.status_code)
            if response.status_code == 200:
                data = response.json()
                country = data["location"]["country"]
                region = data["location"]["region"]
                city = data["location"]["name"]
                temp = data["current"]["temp_c"]
                feels_like = data["current"]["feelslike_c"]
                icon = data["current"]["condition"]["icon"]
                text = data["current"]["condition"]["text"]
                weather ={
                    "country" : country,
                    "region" : region,
                    "city" : city,
                    "temp" : round(temp),
                    "feelslike" : round(feels_like),
                    "icon" : "https:" + icon,
                    "condition" : text
                }
            else:
                error = "City not found"
    #df = pd.DataFrame([weather])
    return render_template("index.html",weather = weather,error = error)
if __name__ == "__main__":
    app.run(debug=True)