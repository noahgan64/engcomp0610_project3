from flask import Flask, jsonify, request, render_template
#Flask : jsonify(translates python data to read in browser), request(lets code read user input), render_template(sends template to brower)
import pandas as pd
#Imports pandas and renames it in the file
from datetime import date
#Built-in, needed for new game each day

app = Flask(__name__)
players = pd.read_csv("data/players.csv")
clue_order = ["position", "career_stat", "draft_year", "teams", "college", "jersey_number"]

@app.route("/")
def home():
    return render_template("index.html")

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
    todays_player = players.iloc[date.today().toordinal() % len(players)]#day number divided by player count, remainder picks today's row
    correct = typed == todays_player["name"].lower()
    return jsonify({"correct":correct})

@app.route("/api/reveal")
def reveal():
    p = players.iloc[date.today().toordinal() % len(players)]
    return jsonify({
        "name": p["name"],
        "position": p["position"],
        "jersey_number": str(p["jersey_number"]).split(", ")[-1],
        "teams": p["teams"].split(", ")[-1],
        "image": "/static/images/" + p["name"].lower().replace(" ", "-") + ".jpg"
    })

@app.route("/api/names")
def names():
    return jsonify(sorted(players["name"].tolist()))