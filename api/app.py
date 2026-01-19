from flask import Flask, jsonify
import requests

app = Flask(__name__)

GITHUB_API = "https://api.github.com/users/{user}/gists"

@app.route("/<username>", methods=["GET"])
def get_gists(username):
    response = requests.get(GITHUB_API.format(user=username))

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

    return jsonify(result)

@app.route("/")
def home():
    return "Flask app is running successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
