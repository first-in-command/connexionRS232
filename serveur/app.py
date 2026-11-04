from flask import Flask, request, session, redirect, abort
from werkzeug.security import check_password_hash
from markupsafe import escape
import mysql.connector

app = Flask(__name__)
app.secret_key = "change-moi"

# Description des tables : la clé, puis les champs (colonne, libellé, type de case)
TABLES = {
    "capteurs": {
        "titre": "Capteurs",
        "cle": "num_Capteur",
        "champs": [("nom_Capteur", "Nom", "text"),
                   ("emplacement", "Emplacement", "text")],
    },
    "mesurandes": {
        "titre": "Mesurandes",
        "cle": "num_Mesure",
        "champs": [("lib_Mesure", "Libellé", "text"),
                   ("unite_Mesurandes", "Unité", "text")],
    },
    "mesure": {
        "titre": "Mesures",
        "cle": "id_Mesure",
        "champs": [("num_Capteur", "N° capteur", "number"),
                   ("num_Mesure", "N° mesurande", "number"),
                   ("date_Mesure", "Date", "datetime-local"),
                   ("val_Mesure", "Valeur", "number")],
    },
}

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
            return redirect("/table/capteurs")
        erreur = "Nom ou mot de passe incorrect"
    return PAGE_LOGIN.format(erreur=erreur)

@app.route("/accueil")
def accueil():
    return redirect("/table/capteurs")

def formulaire(action, bouton, champs, avec_num):
    html = '<form method="post"><input type="hidden" name="action" value="' + action + '">'
    if avec_num:
        html += 'N° : <input name="num" size="4" required> '
    for colonne, libelle, type_case in champs:
        pas = ' step="any"' if type_case == "number" else ""
        html += libelle + ' : <input name="' + colonne + '" type="' + type_case + '"' + pas + '> '
    html += '<button>' + bouton + '</button></form>'
    return html

@app.route("/table/<nom>", methods=["GET", "POST"])
def page_table(nom):
    if "nom" not in session:
        return redirect("/")
    if nom not in TABLES:
        abort(404)

    t = TABLES[nom]
    cle = t["cle"]
    colonnes = [c[0] for c in t["champs"]]
    message = ""
    bdd = connexion_bdd()
    curseur = bdd.cursor()

    if request.method == "POST":
        if session["autor"] != 1:
            message = "Vous n'avez pas le droit de modifier."
        else:
            action = request.form["action"]
            valeurs = [request.form.get(c) or None for c in colonnes]
            try:
                if action == "ajout":
                    trous = ", ".join(["%s"] * len(colonnes))
                    sql = "INSERT INTO " + nom + " (" + ", ".join(colonnes) + ") VALUES (" + trous + ")"
                    curseur.execute(sql, valeurs)
                elif action == "maj":
                    sets = ", ".join(c + " = %s" for c in colonnes)
                    sql = "UPDATE " + nom + " SET " + sets + " WHERE " + cle + " = %s"
                    curseur.execute(sql, valeurs + [request.form["num"]])
                elif action == "suppr":
                    sql = "DELETE FROM " + nom + " WHERE " + cle + " = %s"
                    curseur.execute(sql, (request.form["num"],))
                bdd.commit()
                message = "Commande exécutée (" + str(curseur.rowcount) + " ligne(s))"
            except mysql.connector.Error as e:
                message = "Erreur : " + str(e)

    curseur.execute("SELECT " + cle + ", " + ", ".join(colonnes) + " FROM " + nom)
    lignes = curseur.fetchall()
    bdd.close()

    menu = " | ".join('<a href="/table/' + n + '">' + TABLES[n]["titre"] + '</a>' for n in TABLES)
    entetes = "<th>N°</th>" + "".join("<th>" + c[1] + "</th>" for c in t["champs"])
    tableau = ""
    for ligne in lignes:
        tableau += "<tr>" + "".join("<td>" + str(escape("" if v is None else v)) + "</td>" for v in ligne) + "</tr>"

    return (
        "<p>Connecté : " + str(escape(session["nom"])) + ' | <a href="/deconnexion">Se déconnecter</a></p>'
        + "<p>" + menu + "</p>"
        + "<h1>" + t["titre"] + "</h1>"
        + '<table border="1" cellpadding="5"><tr>' + entetes + "</tr>" + tableau + "</table>"
        + '<p style="color:blue">' + str(escape(message)) + "</p>"
        + "<h3>Ajouter</h3>" + formulaire("ajout", "Ajouter", t["champs"], False)
        + "<h3>Modifier</h3>" + formulaire("maj", "Modifier", t["champs"], True)
        + "<h3>Supprimer</h3>" + formulaire("suppr", "Supprimer", [], True)
    )

@app.route("/deconnexion")
def deconnexion():
    session.clear()
    return redirect("/")

app.run(host="0.0.0.0", port=5000, debug=True)