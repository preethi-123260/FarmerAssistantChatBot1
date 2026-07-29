from flask import Flask
from flask import jsonify
from flask import render_template
from flask import request

import mysql.connector
import joblib

app = Flask(__name__)
model = joblib.load("crop_model.pkl")
# MySQL Connection Function
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vidhya2003",
        database="farmer_assistant"
    )
def is_telugu(text):
    return any('\u0C00' <= ch <= '\u0C7F' for ch in text)
# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Crop Guidance
@app.route("/crop/<crop_name>")
def crop_details(crop_name):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM crops WHERE crop_name=%s",
        (crop_name,)
    )

    crop = cursor.fetchone()

    cursor.close()
    conn.close()

    return jsonify(crop)

# Pest Control
@app.route("/pest/<crop_name>")
def pest_details(crop_name):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM pests WHERE crop_name=%s",
        (crop_name,)
    )

    pests = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(pests)

# Market Prices
@app.route("/market/<crop_name>")
def market_details(crop_name):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM market_prices WHERE crop_name=%s",
        (crop_name,)
    )

    prices = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(prices)
@app.route("/crop-guidance")
def crop_guidance():
    return render_template("crop_guidance.html")

@app.route("/pest-control")
def pest_control():
    return render_template("pest_control.html")

@app.route("/market-prices")
def market_prices():
    return render_template("market_prices.html")

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")



# ADD THE CHAT ROUTE HERE
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    message = data["message"].lower()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    crop_name = None

    if "paddy" in message or "rice" in message or "వరి" in message:
        crop_name = "Paddy"

    elif "maize" in message or "మొక్కజొన్న" in message:
        crop_name = "Maize"

    elif "cotton" in message or "పత్తి" in message:
        crop_name = "Cotton"

    if crop_name:

        cursor.execute(
            "SELECT * FROM crops WHERE crop_name=%s",
            (crop_name,)
        )

        crop = cursor.fetchone()

        cursor.close()
        conn.close()

       
        if crop:

            if is_telugu(message):

                crop_telugu = {
                    "Paddy": "వరి",
                    "Maize": "మొక్కజొన్న",
                    "Cotton": "పత్తి"
                }
                season_telugu = {
                    "Kharif": "ఖరీఫ్",
                    "Rabi": "రబీ"
                }

                soil_telugu = {
                    "Black Soil": "నల్ల నేల",
                    "Clay and Loamy": "బంకమట్టి మరియు లోమీ నేల"
                }

                fertilizer_telugu = {
                    "Organic Manure": "సేంద్రియ ఎరువులు",
                    "Urea, DAP, Potash": "యూరియా, DAP, పొటాష్"
                }
                irrigation_telugu = {
                    "Regular Irrigation": "క్రమం తప్పకుండా నీటిపారుదల",
                    "Every 7 days": "ప్రతి 7 రోజులకు ఒకసారి",
                    "Every 10 days": "ప్రతి 10 రోజులకు ఒకసారి"
                }
                harvest_telugu = {
                    "120-150 Days": "120-150 రోజులు",
                    "150-180 Days": "150-180 రోజులు"
                }

                yield_telugu = {
                    "15-20 Quintals/Acre": "ఎకరానికి 15-20 క్వింటాళ్లు",
                    "25-35 Quintals/Acre": "ఎకరానికి 25-35 క్వింటాళ్లు"
                }

                reply = f"""
పంట: {crop_telugu.get(crop['crop_name'], crop['crop_name'])}
సీజన్: {season_telugu.get(crop['season'], crop['season'])}
నేల రకం: {soil_telugu.get(crop['soil_type'], crop['soil_type'])}
ఎరువులు: {fertilizer_telugu.get(crop['fertilizer'], crop['fertilizer'])}
నీటిపారుదల: {irrigation_telugu.get(crop['irrigation'], crop['irrigation'])}
పంట కోత: {harvest_telugu.get(crop['harvest_time'], crop['harvest_time'])}
దిగుబడి: {yield_telugu.get(crop['yield_info'], crop['yield_info'])}
"""

            else:

                reply = f"""
    Crop: {crop['crop_name']}
    Season: {crop['season']}
    Soil: {crop['soil_type']}
    Fertilizer: {crop['fertilizer']}
    Irrigation: {crop['irrigation']}
    Harvest: {crop['harvest_time']}
    Yield: {crop['yield_info']}
"""
        else:
            reply = "Crop information not found."
    else:
        reply = "Please ask about Paddy, Maize or Cotton."

    return jsonify({"response": reply})


@app.route("/crop-recommendation")
def crop_recommendation():
    return render_template("crop_recommendation.html")



@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    N = float(data["N"])
    P = float(data["P"])
    K = float(data["K"])
    temperature = float(data["temperature"])
    humidity = float(data["humidity"])
    ph = float(data["ph"])
    rainfall = float(data["rainfall"])

    prediction = model.predict([[N, P, K, temperature, humidity, ph, rainfall]])

    return jsonify({
        "crop": prediction[0]
    })
if __name__ == "__main__":
    app.run(debug=True)
