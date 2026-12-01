from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)
players = pd.read_csv("data/players.csv")

@app.route("/api/puzzle")
def puzzle():
    return jsonify({"player_count": len(players)})