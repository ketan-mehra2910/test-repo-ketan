from flask import Flask, jsonify, request
import requests
import time

app = Flask(__name__)

GITHUB_API = "https://api.github.com/users/{user}/gists"

# Simple in-memory cache
CACHE = {}
CACHE_TTL = 60  # seconds


def get_cache_key(username, page, per_page):
    return f"{username}:{page}:{per_page}"


@app.route("/<username>", methods=["GET"])
def get_gists(username):
    # Pagination params with defaults
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=5, type=int)

    cache_key = get_cache_key(username, page, per_page)
    current_time = time.time()

    # Check cache
    if cache_key in CACHE:
        cached_data, timestamp = CACHE[cache_key]
        if current_time - timestamp < CACHE_TTL:
            return jsonify({
                "source": "cache",
                "page": page,
                "per_page": per_page,
                "data": cached_data
            })

    # Call GitHub API
    response = requests.get(
        GITHUB_API.format(user=username),
        params={"page": page, "per_page": per_page},
        timeout=5
    )

    if response.status_code != 200:
        return jsonify({"error": "User not found"}), response.status_code

    gists = response.json()

    result = [
        {
            "id": gist["id"],
            "url": gist["html_url"],
            "description": gist["description"],
            "public": gist["public"]
        }
        for gist in gists
    ]

    # Store in cache
    CACHE[cache_key] = (result, current_time)

    return jsonify({
        "source": "github",
        "page": page,
        "per_page": per_page,
        "data": result
    })


@app.route("/")
def home():
    return "Flask app is running successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
