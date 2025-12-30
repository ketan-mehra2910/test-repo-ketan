## :warning: Please read these instructions carefully and entirely first
* Clone this repository to your local machine.
* Use your IDE of choice to complete the assignment.
* When you have completed the assignment, you need to  push your code to this repository and [mark the assignment as completed by clicking here](https://app.snapcode.review/submission_links/84816ede-9b6b-40bf-adef-cf92762a1921).
* Once you mark it as completed, your access to this repository will be revoked. Please make sure that you have completed the assignment and pushed all code from your local machine to this repository before you click the link.

## Operability Take-Home Exercise

Welcome to the start of our recruitment process for Operability Engineers. It was great to speak to you regarding an opportunity to join the Equal Experts network!

Please write code to deliver a solution to the problems outlined below.

We appreciate that your time is valuable and do not expect this exercise to **take more than 90 minutes**. If you think this exercise will take longer than that, I **strongly** encourage you to please get in touch to ask any clarifying questions.

### Submission guidelines
**Do**

**Don't**

Expect the reviewer to dedicate a machine to review the test by:


### Exercise
If you have any questions on the below exercise, please do get in touch and we’ll answer as soon as possible.

#### Build an API, test it, and package it into a container

## Run Locally & Production

Use the following concise steps to run the service locally for development and to run it in a production-like environment (containerized).

Local (development)

```bash
cd api
python -m pip install --user -r requirements.txt
python -m pytest -q
python app.py
```

Explanation: installs dependencies, runs tests, then starts the Flask development server on `0.0.0.0:8080` for quick local testing.

Production (containerized)

1) Build the Docker image

```bash
cd api
docker build -t gists-api:latest .
```

2) Run the container (foreground)

```bash
docker run --rm -p 8080:8080 gists-api:latest
```

3) Run the container (detached, restart policy)

```bash
docker run -d --restart unless-stopped -p 8080:8080 --name gists-api gists-api:latest
```

Explanation: the container exposes `8080` and the app will be reachable at `http://<host>:8080/<user>`. For production-grade deployment consider running the app behind a reverse proxy and using a WSGI server (e.g. `gunicorn`) inside the image.

Optional (production WSGI example)

```bash
# Install gunicorn in the environment
python -m pip install --user gunicorn
# Run gunicorn with 4 workers binding to port 8080
gunicorn -w 4 -b 0.0.0.0:8080 app:app
```

Explanation: `gunicorn` runs the Flask app with multiple workers; prefer this over the built-in Flask dev server for higher concurrency in production.
Best of luck,  
Equal Experts
__________________________________________
[^1]: For example Go, Python or Ruby but not Bash or Powershell.  
[^2]: https://docs.github.com/en/rest/gists/gists?apiVersion=2022-11-28
