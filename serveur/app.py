from flask import Flask, request, session, redirect
from werkzeug.security import check_password_hash
import mysql.connector

app = Flask(__name__)
app.secret_key = "change-moi"

def connexion_bdd():
    return mysql.connector.connect(host="localhost", user="root", password="", database="voitures")

PAGE_LOGIN = """
<h1>Connexion</h1>
<form method="post">
  <p>Nom : <input name="nom"></p>
  <p>Mot de passe : <input name="mdp" type="password"></p>
  <button>Se connecter</button>
</form>
<p style="color:red">{erreur}</p>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    erreur = ""
    if request.method == "POST":
        bdd = connexion_bdd()
        curseur = bdd.cursor()
        curseur.execute("SELECT mdp_User, autor_User FROM user WHERE nom_User = %s",
                        (request.form["nom"],))
        ligne = curseur.fetchone()
        bdd.close()
        if ligne and check_password_hash(ligne[0], request.form["mdp"]):
            session["nom"] = request.form["nom"]
            session["autor"] = ligne[1]
            return redirect("/accueil")
        erreur = "Nom ou mot de passe incorrect"
    return PAGE_LOGIN.format(erreur=erreur)

@app.route("/accueil")
def accueil():
    if "nom" not in session:
        return redirect("/")
    return f"<h1>Bienvenue {session['nom']} !</h1><a href='/deconnexion'>Se déconnecter</a>"

@app.route("/deconnexion")
def deconnexion():
    session.clear()
    return redirect("/")

app.run(host="0.0.0.0", port=5000, debug=True)