"""WSGI entry point for Windows and Vercel."""

from flask import Flask, jsonify, render_template, request

from checker.validation import LINES, validate_batch

app = Flask(__name__, static_folder="public/assets", static_url_path="/assets")
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024


@app.after_request
def headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    if request.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.errorhandler(413)
def too_large(_):
    return jsonify(error="Request too large. Split it into smaller batches (256 KiB each)."), 413


@app.post("/api/validate")
def validate():
    body = request.get_json(silent=True)
    if not isinstance(body, dict) or not isinstance(body.get("input"), str):
        return jsonify(error="Send a JSON object with an input string."), 400
    text, offset = body["input"], body.get("offset", 0)
    if type(offset) is not int or not 0 <= offset <= 1_000_000:
        return jsonify(error="Invalid line offset."), 400
    if len(LINES.split(text, maxsplit=500)) > 500:
        return jsonify(error="Use at most 500 lines per API request."), 413
    if any(0xD800 <= ord(c) <= 0xDFFF for c in text):
        return jsonify(error="Invalid Unicode text."), 400
    return jsonify(validate_batch(text, offset=offset))
