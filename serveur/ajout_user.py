from werkzeug.security import generate_password_hash
import mysql.connector

nom = "admin"
mdp = "admin123"
autor = 1

bdd = mysql.connector.connect(host="localhost", user="root", password="", database="voitures")
curseur = bdd.cursor()
curseur.execute(
    "INSERT INTO user (nom_User, mdp_User, autor_User) VALUES (%s, %s, %s)",
    (nom, generate_password_hash(mdp), autor)
)
bdd.commit()
bdd.close()
print("Utilisateur ajouté :", nom)
