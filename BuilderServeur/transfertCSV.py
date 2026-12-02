#hello
#lire le fichier
#reconnaitre la commande
#remplacer les données dans le fichier 
import csv 
import os
import hashlib 
path = (os.path.dirname(__file__)) #pour un chemin relatif

def hach(txt):
    return hashlib.sha256(txt.encode("utf-8")).hexdigest() #ligne écrite par IA, sert à hacher le string

def login(user,password):
    with open(path+"\\userpassword.csv",encoding="utf-8-sig") as up_file:
        up_content=csv.reader(up_file,delimiter=',')
        for line in up_content:
            if line[0]==hach(user):
                if line[1]==hach(password):
                        return 'connected'
                else:
                    return 'wrong password'
        return 'user doesn\'t exists'


#def liste():

#def ajout():

#def maj():

#def suppr():


with open(path+"\\Debug\\Builderdata.csv", "r") as csv_file:
    csv_content = csv.reader(csv_file,delimiter=';') 
    for line in csv_content:
        #line[0] <- Ligne contenant la ligne de commande
        if line[0]=="":
            print("Erreur lors de la transmission")
        elif line[0]=="LOGIN":
            print(login(line[1],line[2]))
            result = [["ouaf","ouaf","ouaf"],["ouaf","ouaf","ouaf"],["ouaf","ouaf","ouaf"]]
            with open(path+"\\Debug\\test.csv","w", newline="", encoding="utf-8")as test_file:
                csv_writer=csv.writer(test_file)
                for line in result:
                    csv_writer.writerow(line)
        elif line[0]=="LISTE":
            print()
        elif line[0]=="AJOUT":
            print()
        elif line[0]=="MAJ":
            print()
        elif line[0]=="SUPPR":
            print()