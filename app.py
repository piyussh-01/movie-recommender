from flask import Flask, jsonify, render_template, request

from db import query
from recommender import for_you, similar_to

app = Flask(__name__)


def load_movies():
    rows = query(
        """
        SELECT m.id, m.title, m.year, m.director, r.stars,
               GROUP_CONCAT(g.name ORDER BY g.name) AS genres
        FROM movies m
        JOIN movie_genres mg ON mg.movie_id = m.id
        JOIN genres g ON g.id = mg.genre_id
        LEFT JOIN ratings r ON r.movie_id = m.id
        GROUP BY m.id, m.title, m.year, m.director, r.stars
        ORDER BY m.title
        """
    )
    for row in rows:
        row["genres"] = row["genres"].split(",")
    return rows


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/movies")
def movies():
    search = request.args.get("search", "").strip().lower()
    genre = request.args.get("genre", "")
    result = [
        m for m in load_movies()
        if search in m["title"].lower() and (not genre or genre in m["genres"])
    ]
    return jsonify(result)


@app.get("/api/genres")
def genres():
    return jsonify([g["name"] for g in query("SELECT name FROM genres ORDER BY name")])


@app.get("/api/movies/<int:movie_id>/similar")
def similar(movie_id):
    return jsonify(similar_to(movie_id, load_movies()))


@app.get("/api/recommendations")
def recommendations():
    return jsonify(for_you(load_movies()))


@app.post("/api/ratings")
def rate():
    data = request.get_json(silent=True) or {}
    movie_id, stars = data.get("movie_id"), data.get("stars")
    if type(movie_id) is not int or type(stars) is not int or not 1 <= stars <= 5:
        return jsonify(error="movie_id and stars (1-5) are required"), 400
    if not query("SELECT id FROM movies WHERE id = %s", (movie_id,)):
        return jsonify(error="movie not found"), 404
    query(
        "INSERT INTO ratings (movie_id, stars) VALUES (%s, %s) "
        "ON DUPLICATE KEY UPDATE stars = %s",
        (movie_id, stars, stars),
        write=True,
    )
    return jsonify(ok=True)


if __name__ == "__main__":
    app.run(debug=True)
