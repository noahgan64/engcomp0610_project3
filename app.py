from flask import Flask, jsonify, request, render_template
import pandas as pd
from datetime import date

app = Flask(__name__)
players = pd.read_csv("data/players.csv")
clue_order = ["position", "career_stat", "draft_year", "teams", "college", "jersey_number"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/puzzle")
def puzzle():
    day_number = date.today().toordinal()
    row_number = day_number % len(players)
    todays_player = players.iloc[row_number]
    return jsonify({"position": todays_player["position"]})

@app.route("/api/clue")
def clue():
    n = int(request.args.get("n", 0))
    todays_player = players.iloc[date.today().toordinal() % len(players)]
    if n >= len(clue_order):
        return jsonify({"error": "no more clues"}), 400
    column = clue_order[n]
    return jsonify({"label": column, "text": str(todays_player[column])})

@app.route("/api/guess")
def guess():
    typed = request.args.get("name", "").strip().lower()
    todays_player = players.iloc[date.today().toordinal() % len(players)]
    correct = typed == todays_player["name"].lower()
    return jsonify({"correct":correct})

@app.route("/api/reveal")
def reveal():
    p = players.iloc[date.today().toordinal() % len(players)]
    return jsonify({
        "name": p["name"],
        "position": p["position"],
        "jersey_number": str(p["jersey_number"]).split(", ")[-1],
        "teams": p["teams"].split(", ")[-1]
    })