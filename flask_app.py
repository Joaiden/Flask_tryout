from flask import Flask

app=Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hallo wereld, welkom bij mijn eerste Flask app!</p>"