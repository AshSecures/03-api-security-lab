from flask import Flask, request
import requests

app = Flask(__name__)

@app.route("/fetch")
def fetch():
    url = request.args.get("url")
    response = requests.get(url)
    return response.text

users = {
    "1": {"name": "Alice"},
    "2": {"name": "Bob"}
}

@app.route("/user/<id>")
def get_user(id):
    return users.get(id, "User not found")

@app.route("/admin")
def admin():
    role = request.headers.get("Role")

    if role == "admin":
        return "Welcome admin"
    return "Access denied"

@app.route("/internal")
def internal():
    return "Sensitive internal data - DO NOT EXPOSE"

if __name__ == "__main__":
    app.run(debug=True, port=5000)