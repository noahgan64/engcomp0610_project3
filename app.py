from flask import Flask, jsonify
import pandas as pd
from datetime import date

app = Flask(__name__)
players = pd.read_csv("data/players.csv")

@app.route("/api/puzzle")
def puzzle():
    day_number = date.today().toordinal()
    row_number = day_number % len(players)
    todays_player = players.iloc[row_number]
    return jsonify({"position": todays_player["position"]})