
from flask import Flask, jsonify, render_template_string, request
from urllib.parse import urlparse
import re

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kick Dashboard</title>
<style>
body {
    background: #101010;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 35px 15px;
}
.container {
    max-width: 420px;
    margin: auto;
    background: #1b1b1b;
    padding: 22px;
    border-radius: 16px;
}
h1 { color: #53fc18; }
input, button {
    width: 100%;
    box-sizing: border-box;
    padding: 15px;
    margin-top: 12px;
    border: none;
    border-radius: 9px;
}
input {
    background: #292929;
    color: white;
}
button {
    background: #53fc18;
    font-weight: bold;
}
#status {
    margin-top: 22px;
    color: #53fc18;
}
</style>
</head>
<body>
<div class="container">
<h1>kick dashboard</h1>
<p>streamer lookup</p>

<input id="url" placeholder="https://kick.com/streamername">

<button onclick="lookup()">check streamer</button>

<p id="status">waiting for lookup...</p>
</div>

<script>
async function lookup() {
    const status = document.getElementById("status");
    const url = document.getElementById("url").value.trim();

    status.textContent = "checking...";

    try {
        const response = await fetch("/lookup", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({url: url})
        });

        const data = await response.json();
        status.textContent = data.message;

    } catch (error) {
        status.textContent = "connection failed";
    }
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify(status="backend connected")

@app.route("/lookup", methods=["POST"])
def lookup():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()

    if not url:
        return jsonify(message="please enter a kick URL"), 400

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)

    if parsed.netloc.lower() not in ["kick.com", "www.kick.com"]:
        return jsonify(message="please enter a valid kick.com URL"), 400

    username = parsed.path.strip("/").split("/")[0]

    if not re.fullmatch(r"[A-Za-z0-9_]+", username):
        return jsonify(message="invalid channel URL"), 400

    return jsonify(
        message=f"URL accepted! Channel: {username}"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
