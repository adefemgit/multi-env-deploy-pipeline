import os
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)

STARTED_AT = datetime.now(timezone.utc).isoformat()


@app.get("/")
def index():
    env = os.getenv("APP_ENV", "local")
    return jsonify(message=f"Hello from the {env} environment!")


@app.get("/health")
def health():
    # The pipeline curls this after each deploy. Anything other than HTTP 200 = failed deploy.
    return jsonify(status="ok"), 200


@app.get("/version")
def version():
    return jsonify(
        environment=os.getenv("APP_ENV", "local"),
        version=os.getenv("APP_VERSION", "dev-build"),
        hostname=socket.gethostname(),  # inside Docker this is the container ID
        started_at=STARTED_AT,
    )


if __name__ == "__main__":
    # Only used for quick local runs (python app.py). In Docker we use gunicorn instead.
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
