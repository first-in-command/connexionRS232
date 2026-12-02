#hello
#lire le fichier
#reconnaitre la commande
#remplacer les données dans le fichier 


import csv 
import os 
path = (os.path.dirname(__file__)) #pour un chemin relatif
with open(path+"\\utilisateurs.csv", "r") as csv_file:
    csv_content = csv.reader(csv_file,delimiter=';')
    print(csv_content)
    for line in csv_content:
        print(line[1])
