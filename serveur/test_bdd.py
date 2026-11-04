import mysql.connector

bdd = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="voitures"
)
curseur = bdd.cursor()
curseur.execute("SHOW TABLES")

for table in curseur.fetchall():
    print(table[0])

bdd.close()
