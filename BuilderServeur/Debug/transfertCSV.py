import csv 
import os
import hashlib 
path = (os.path.dirname(__file__)) #pour un chemin relatif
#userpassword : hello:world , admin:admin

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
                ret='succès'
            else:
                ret='mauvais mot de passe'
    if ret=='':
        ret='pas d\'utilisateur correspondant'
    file.close
    return ret


#def liste():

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
            datacsv.write('LOGIN prend 2 arguments -> '+ str(len(content)-1) +' donné(s).')
            datacsv.close() 
    #faire les autres commandes


main()
