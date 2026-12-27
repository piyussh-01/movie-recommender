"""Content-based recommendation: movies are similar if they share genres/director."""


def similarity(a, b):
    genres_a, genres_b = set(a["genres"]), set(b["genres"])
    union = genres_a | genres_b
    score = len(genres_a & genres_b) / len(union) if union else 0  # Jaccard, 0 to 1
    if a["director"] == b["director"]:
        score += 0.5
    return score


def similar_to(movie_id, movies, limit=6):
    target = next((m for m in movies if m["id"] == movie_id), None)
    if target is None:
        return []
    scored = [(similarity(target, m), m) for m in movies if m["id"] != movie_id]
    scored.sort(key=lambda pair: (-pair[0], pair[1]["title"]))
    return [m for score, m in scored[:limit] if score > 0]


def for_you(movies, limit=6):
    """Score unrated movies by their similarity to what you rated.
    4-5 stars pull similar movies up, 1-2 stars push them down, 3 is neutral."""
    rated = [m for m in movies if m["stars"]]
    scored = []
    for movie in movies:
        if movie["stars"]:
            continue
        score = sum(similarity(movie, r) * (r["stars"] - 3) for r in rated)
        if score > 0:
            scored.append((score, movie))
    scored.sort(key=lambda pair: (-pair[0], pair[1]["title"]))
    return [m for _, m in scored[:limit]]
