from flask import Flask, jsonify, render_template
from flask_cors import CORS
import sqlite3
from pathlib import Path

app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)
DB = "data/netflix.db"

def query(sql, params=()):
    if not Path(DB).exists():
        return []
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute(sql, params).fetchall()]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/summary")
def summary():
    rows = query("""SELECT COUNT(*) total,
        SUM(CASE WHEN type='Movie' THEN 1 ELSE 0 END) movies,
        SUM(CASE WHEN type='TV Show' THEN 1 ELSE 0 END) tv_shows
        FROM netflix_titles""")
    return jsonify(rows[0] if rows else {})

@app.route("/api/type")
def by_type():
    return jsonify(query("SELECT type, COUNT(*) value FROM netflix_titles GROUP BY type"))

@app.route("/api/years")
def by_year():
    return jsonify(query("""SELECT release_year label, COUNT(*) value
        FROM netflix_titles GROUP BY release_year ORDER BY release_year"""))

@app.route("/api/ratings")
def ratings():
    return jsonify(query("""SELECT rating label, COUNT(*) value FROM netflix_titles
        GROUP BY rating ORDER BY value DESC LIMIT 10"""))

@app.route("/api/countries")
def countries():
    return jsonify(query("""SELECT TRIM(SUBSTR(country || ',',1,INSTR(country || ',',',')-1)) label,
        COUNT(*) value FROM netflix_titles WHERE country <> 'Unknown'
        GROUP BY label ORDER BY value DESC LIMIT 10"""))

@app.route("/api/search")
def search():
    return jsonify(query("""SELECT show_id, title, type, release_year, rating, duration
        FROM netflix_titles ORDER BY release_year DESC LIMIT 100"""))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
