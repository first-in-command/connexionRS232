import os
import hashlib 
import sqlite3

path = (os.path.dirname(__file__)) #pour un chemin relatif
#userpassword : hello:world , admin:admin
existingtable=['capting'] #pas très propre, on pourrait vérifier si la table existe dans la bdd (mais je sais pas comment faire haha)

def database_creator(): #crée une table 'capting' // A modifier si on veut rajouter des valeurs manuellement
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS capting")
    cursor.execute("CREATE TABLE IF NOT EXISTS capting (name TEXT, temp INTEGER, pressure INTEGER)")
    #Ne PAS mettre des noms trop longs pour éviter le débordement de mémoire
    cursor.execute("INSERT INTO capting VALUES ('salon', 23,4)")
    cursor.execute("INSERT INTO capting VALUES ('john', 22,3)")
    cursor.execute("INSERT INTO capting VALUES ('solaire', 6000,400)")
    connection.commit()
    connection.close()

def hach(txt):
    return hashlib.sha256(txt.encode("utf-8")).hexdigest() #ligne écrite par IA, sert à hacher le string

def aide(commande):
    if commande=='LOGIN':
        ret='LOGIN;utilisateur;mot_de_passe'
    elif commande=='LISTE':
        ret='LISTE;table[;nom_capteur]'
    elif commande=='AJOUT':
        ret='AJOUT;table;nom_capteur;temp;pressure'
    elif commande=='MAJ':
        ret='MAJ;table;nom_capteur;temp;pressure'
    elif commande=='SUPPR':
        ret='SUPPR;table;nom_capteur'
    elif commande=='FIN':
        ret='FIN;'
    else:
        ret='Commandes : LOGIN, LISTE, AJOUT, MAJ, SUPPR, FIN.'
    return ret 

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
    return ret #simple string

def liste(table='',ligne='%'):
    if table not in existingtable: 
        return 'La table renseignée n\'existe pas'
    # Accès à la table
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM "+table+" WHERE name LIKE ?", (ligne,))
    rows = cursor.fetchall()
    #affreusement écrit, on ne peut renvoyer cela
    ret=''
    for row in rows:
        for i in row:
            ret+=str(i)+";"
        ret = ret[:-1] #enleve le dernier ; de la ligne
        ret+='\n'
    ret=ret[:-1] #pour enlever le \n final
    connection.close()
    return(ret) #resultat sous la forme donnée1;donnée2;donnée3 (...)

def ajout(table, nom_capteur, temp, pressure):
    if table not in existingtable:
        return 'La table renseignée n\'existe pas'
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("INSERT INTO "+table+" VALUES (?, ?, ?)", (nom_capteur, temp, pressure)) #? est remplacé par les valeurs dans le tuple (pour éviter les injections)
    connection.commit()
    connection.close()
    return 'OKAjout'

def maj(table, nom_capteur, temp, pressure):
    if table not in existingtable:
            return 'La table renseignée n\'existe pas'
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("UPDATE "+table+" SET temp = ? WHERE name = ?", (temp, nom_capteur))
    cursor.execute("UPDATE "+table+" SET pressure = ? WHERE name = ?", (pressure, nom_capteur))
    nb = cursor.rowcount  # nombre de lignes modifiées
    connection.commit()
    connection.close()
    if nb == 0:
        return 'NOMaj'
    return 'OKMaj'

def suppr(table,nom_capteur):
    if table not in existingtable:
            return 'La table renseignée n\'existe pas'
    connection = sqlite3.connect(path +"\\data.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM "+table+" WHERE name = ?", (nom_capteur,))
    nb = cursor.rowcount  # nombre de lignes supprimées
    connection.commit()
    connection.close()
    if nb == 0:
        return 'NOSuppr'
    return 'OKSuppr'

def main():
    datacsv=open(path+'\\Builderdata.csv','r')
    data=datacsv.read().strip() #pour les fonctions prenant un nombre indéfini d'arguments
    content=data.split(';') 
    trame=content[0]
    datacsv.close()
    #------COMMANDES------
    #------login------
    if trame=='LOGIN':
        if len(content)==3:
            datacsv=open(path+'\\Builderdata.csv','w')
            datacsv.write(login(content[1],content[2]))
            datacsv.close()
        else: 
            datacsv=open(path+'\\Builderdata.csv','w')
            datacsv.write('LOGIN prend 2 arguments -> '+ str(len(content)-1) +' donné(s). ')
            datacsv.close()
    #------liste------
    elif trame=='LISTE':
            if len(content)==2:
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write(liste(content[1]))
                datacsv.close()
            elif len(content)==3:
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write(liste(content[1],content[2]))
                datacsv.close()
            else: 
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write('LISTE prend 1 arguments -> '+ str(len(content)-1) +' donné(s). ')
                datacsv.close() 
    #------ajout------
    elif trame=='AJOUT':
            if len(content)==5:
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write(ajout(content[1],content[2],content[3],content[4]))
                datacsv.close()
            else: 
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write('AJOUT prend 4 arguments -> '+ str(len(content)-1) +' donné(s). ')
                datacsv.close() 
    
    #------maj------
    elif trame=='MAJ':
            if len(content)==5:
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write(maj(content[1],content[2],content[3],content[4]))
                datacsv.close()
            else: 
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write('MAJ prend 4 arguments -> '+ str(len(content)-1) +' donné(s). ')
                datacsv.close()
    
    #------suppr------
    elif trame=='SUPPR':
            if len(content)==3:
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write(suppr(content[1],content[2]))
                datacsv.close()
            else: 
                datacsv=open(path+'\\Builderdata.csv','w')
                datacsv.write('SUPPR prend 2 arguments -> '+ str(len(content)-1) +' donné(s). ')
                datacsv.close()
    #------fin------
    elif trame=='FIN':
        datacsv=open(path+'\\Builderdata.csv','w')
        datacsv.write('Serveur éteint')
        datacsv.close()
    #------help------
    elif trame=='HELP':
        datacsv=open(path+'\\Builderdata.csv','w')
        if len(content)==2:
            datacsv.write(aide(content[1]))
        else:
            datacsv.write(aide(''))
        datacsv.close()
    #------unknown------
    else: 
        print(trame)
        datacsv=open(path+'\\Builderdata.csv','w')
        datacsv.write('Commande non reconnue. ') 
        datacsv.close() 
    #------------


def debug():
    datacsv=open(path+'\\Builderdata.csv','w')
    datacsv.write('AJOUT;jambon;23;3')
    datacsv.close()
    main()
    datacsv=open(path+'\\Builderdata.csv','r')
    print(datacsv.read())
    datacsv.close()    

#database_creator()
#debug()
main()
