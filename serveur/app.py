from flask import Flask

app = Flask(__name__)

@app.route("/")
def accueil():
    return "<h1>Mon serveur web marche !</h1>"

app.run(host="0.0.0.0", port=5000, debug=True)