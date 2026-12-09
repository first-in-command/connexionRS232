import os
import hashlib 
import sqlite3

path = (os.path.dirname(__file__)) #pour un chemin relatif
#userpassword : hello:world , admin:admin
#=== Commandes Builder -> Serveur ===

#LOGIN;nom;motdepasse -> OK;autor (autor = 0 ou 1) -> REFUS
#LISTE;table -> OK;ligne|ligne|ligne (champs d'une ligne séparés par des virgules, clé en premier)
#AJOUT;capteurs;nom_Capteur;emplacement AJOUT;mesurandes;lib_Mesure;unite_Mesurandes AJOUT;mesure;num_Capteur;num_Mesure;AAAA-MM-JJ HH:MM:SS;valeur -> OK;numero_cree
#MAJ;table;numero;champ1;champ2;... -> OK;nombre_de_lignes_modifiees
#SUPPR;table;numero -> OK;nombre_de_lignes_supprimees
#FIN -> OK

def database_creator(): #this is a poor substitute to the work my "classmate" had to do
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS example (id INTEGER, name TEXT, age INTEGER)")
    cursor.execute("INSERT INTO example VALUES (1, 'alice', 20)")
    cursor.execute("INSERT INTO example VALUES (2, 'bob', 30)")
    cursor.execute("INSERT INTO example VALUES (3, 'eve', 40)")
    connection.commit()
    connection.close()

def hach(txt):
    return hashlib.sha256(txt.encode("utf-8")).hexdigest() #ligne écrite par IA, sert à hacher le string

def login(user,password):
    file = open(path+'\\userpassword.csv','r')
    lines=file.readlines()
    #lines s'affiche sous la forme user,password
    ret=''
    for i in lines:
        if hach(user)==i.split(',')[0]:
            if hach(password.strip())==i.split(',')[1].strip():
                ret='OKConnect'
            else:
                ret='NOConnect'
    if ret=='':
        ret='NOConnect'
    file.close()
    return ret

def liste(table):
    # Accès à la table
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute(str("SELECT "+table+" FROM example"))
    rows = cursor.fetchall()
    print(rows)
    connection.close()


#def ajout():

#def maj():

#def suppr():



def debug():
    datacsv=open(path+'\\Builderdata.csv','w')
    datacsv.write('LOGIN;hello;world')
    datacsv.close()
    datacsv=open(path+'\\Builderdata.csv','r')
    content=datacsv.read().split(';')
    datacsv.close()
    print(content)
    print(len(content))

def main():
    datacsv=open(path+'\\Builderdata.csv','r')
    content=datacsv.read().split(';')
    trame=content[0]
    datacsv.close()
    #------COMMANDES------
    if trame=='LOGIN':
        if len(content)==3:
            datacsv=open(path+'\\Builderdata.csv','w')
            datacsv.write(login(content[1],content[2]))
            datacsv.close()
        else: 
            datacsv=open(path+'\\Builderdata.csv','w')
            datacsv.write('LOGIN prend 2 arguments -> '+ str(len(content)-1) +' donné(s). ')
            datacsv.close() 
   
    
    
    
    elif trame=='FIN':
        datacsv=open(path+'\\Builderdata.csv','w')
        datacsv.write('Fin de transmission !')
        datacsv.close()
    #faire les autres commandes
    else: #cas ou la commande n'est pas reconnue
        datacsv=open(path+'\\Builderdata.csv','w')
        datacsv.write('Commande non reconnue. ') 
        datacsv.close() 
    
#database_creator()
liste('name')
