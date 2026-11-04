from flask import Flask, request, session, redirect
from werkzeug.security import check_password_hash
from markupsafe import escape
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

PAGE_ACCUEIL = """
<h1>Bienvenue {nom}</h1>
<a href="/deconnexion">Se déconnecter</a>

<h2>Capteurs</h2>
<table border="1" cellpadding="5">
<tr><th>N°</th><th>Nom</th><th>Emplacement</th></tr>
{tableau}
</table>
<p style="color:blue">{message}</p>

<h3>Ajouter</h3>
<form method="post">
<input type="hidden" name="action" value="ajout">
Nom : <input name="nom" required> Emplacement : <input name="emplacement">
<button>Ajouter</button>
</form>

<h3>Modifier</h3>
<form method="post">
<input type="hidden" name="action" value="maj">
N° : <input name="num" size="3" required> Nom : <input name="nom" required> Emplacement : <input name="emplacement">
<button>Modifier</button>
</form>

<h3>Supprimer</h3>
<form method="post">
<input type="hidden" name="action" value="suppr">
N° : <input name="num" size="3" required>
<button>Supprimer</button>
</form>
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

@app.route("/accueil", methods=["GET", "POST"])
def accueil():
    if "nom" not in session:
        return redirect("/")
    message = ""
    bdd = connexion_bdd()
    curseur = bdd.cursor()

    if request.method == "POST":
        if session["autor"] != 1:
            message = "Vous n'avez pas le droit de modifier."
        else:
            action = request.form["action"]
            try:
                if action == "ajout":
                    curseur.execute("INSERT INTO capteurs (nom_Capteur, emplacement) VALUES (%s, %s)",
                                    (request.form["nom"], request.form["emplacement"]))
                elif action == "maj":
                    curseur.execute("UPDATE capteurs SET nom_Capteur = %s, emplacement = %s WHERE num_Capteur = %s",
                                    (request.form["nom"], request.form["emplacement"], request.form["num"]))
                elif action == "suppr":
                    curseur.execute("DELETE FROM capteurs WHERE num_Capteur = %s",
                                    (request.form["num"],))
                bdd.commit()
                message = "Commande exécutée"
            except mysql.connector.Error as e:
                message = "Erreur : " + str(e)

    curseur.execute("SELECT num_Capteur, nom_Capteur, emplacement FROM capteurs")
    lignes = curseur.fetchall()
    bdd.close()

    tableau = ""
    for num, nom, emplacement in lignes:
        tableau += f"<tr><td>{num}</td><td>{escape(nom)}</td><td>{escape(emplacement or '')}</td></tr>"

    return PAGE_ACCUEIL.format(nom=escape(session["nom"]), tableau=tableau, message=escape(message))

@app.route("/deconnexion")
def deconnexion():
    session.clear()
    return redirect("/")

app.run(host="0.0.0.0", port=5000, debug=True)