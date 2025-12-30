# Run & Test (local)

Follow these step-by-step commands from the repository root to install dependencies, run tests, run the API locally, and build/run the Docker image.

1) Install dependencies (Python 3.11+ recommended)

```bash
cd api
python -m pip install --user -r requirements.txt
```

Explanation: installs `flask`, `requests`, and `pytest` into your user environment so you can run the app and tests without requiring system-wide changes.

2) Run the automated tests

```bash
python -m pytest -q
```

Explanation: runs the tests in `api/`. The included test calls `/octocat` and asserts response shape and status.

3) Run the API locally (without Docker)

```bash
python app.py
```

Explanation: starts the Flask development server listening on `0.0.0.0:8080`. Visit `http://localhost:8080/octocat` to fetch `octocat` gists.

4) Build the Docker image

```bash
docker build -t gists-api:latest .
```

Explanation: builds an image from `api/Dockerfile`. The image exposes port `8080` and runs `app.py`.

5) Run the Docker container

```bash
docker run --rm -p 8080:8080 gists-api:latest
```

Explanation: maps container port `8080` to host `8080`. The API will be reachable at `http://localhost:8080/<user>`.

Notes:
- The tests perform live calls to the GitHub API; for deterministic tests consider using mocks.
- If `python` or `docker` are not on your PATH, run the appropriate platform-specific executables.
