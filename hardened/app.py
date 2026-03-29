from flask import Flask, request
import requests
import urllib.parse
import socket

app = Flask(__name__)

def is_private_ip(hostname):
    try:
        ip = socket.gethostbyname(hostname)
        return ip.startswith("127.") or ip.startswith("10.") or ip.startswith("192.168")
    except:
        return True


@app.route("/fetch")
def fetch():
    url = request.args.get("url")

    parsed = urllib.parse.urlparse(url)
    hostname = parsed.hostname

    if is_private_ip(hostname):
        return "Blocked: Internal access not allowed"

    response = requests.get(url)
    return response.text

##VULNERABLE CODE##############

#@app.route("/fetch")
#def fetch():
#    url = request.args.get("url")
#    response = requests.get(url)
#    return response.text

users = {
    "1": {"name": "Alice"},
    "2": {"name": "Bob"}
}

@app.route("/user/<id>")
def get_user(id):
    token = request.headers.get("Authorization")

    if token != id:
        return "Unauthorized"

    return users.get(id, "User not found")

##VULNERABLE###
#@app.route("/user/<id>")
#def get_user(id):
#    return users.get(id, "User not found")

@app.route("/admin")
def admin():
    token = request.headers.get("Authorization")

    if token == "secret-admin-token":
        return "Welcome admin"

    return "Access denied"

##VULNERABLE###

#@app.route("/admin")
#def admin():
#    role = request.headers.get("Role")
#
#    if role == "admin":
#        return "Welcome admin"
#    return "Access denied"

@app.route("/internal")
def internal():
    return "Sensitive internal data - DO NOT EXPOSE"

if __name__ == "__main__":
    app.run(debug=True, port=5000)