
from flask import Flask, jsonify, render_template_string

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
            padding: 40px 15px;
        }
        input, button {
            padding: 14px;
            margin: 8px;
            border-radius: 8px;
            border: none;
        }
        button {
            background: #53fc18;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <h1>kick dashboard</h1>
    <p>backend connection tester</p>
    <input id="username" placeholder="Kick username">
    <br>
    <button onclick="check()">test connection</button>
    <p id="status">waiting...</p>

    <script>
        async function check() {
            const status = document.getElementById("status");
            status.textContent = "checking...";
            try {
                const response = await fetch("/health");
                const data = await response.json();
                status.textContent = data.status;
            } catch (e) {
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

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
