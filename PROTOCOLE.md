Contexte : TP BTS CIEL 1re année « Liaison RS232 entre 2 PC ». Je suis l'Étudiant 2 : je développe le PC User Builder (RS232 Builder 2010) qui envoie des commandes par liaison RS232 au PC Serveur. Ma collègue (Étudiant 1) a déjà fait le serveur Python + la base MySQL « voitures » + un client web. Aide-moi à développer ma partie en respectant EXACTEMENT le protocole ci-dessous, sans le modifier sans accord avec ma collègue.

=== Liaison série ===
9600 bauds, 8 bits de données, pas de parité, 1 bit de stop, pas de contrôle de flux.
Câble null modem (2↔3, 3↔2, 5↔5).
Caractères ASCII uniquement (pas d'accents).
Chaque message = une ligne terminée par CR LF (\r\n).
Les champs sont séparés par un point-virgule « ; ».
Après chaque envoi, le Builder attend UNE ligne de réponse (timeout 3 secondes).

=== Base de données « voitures » (côté serveur) ===
- user : id_user, nom_User, mdp_User (chiffré), autor_User (1 = droit de modifier)
- capteurs : num_Capteur (clé), nom_Capteur, emplacement
- mesurandes : num_Mesure (clé), lib_Mesure, unite_Mesurandes
- mesure : id_Mesure (clé), num_Capteur, num_Mesure, date_Mesure, val_Mesure
Une mesure doit référencer un capteur et une mesurande existants.

=== Commandes Builder -> Serveur ===
1. Identification (obligatoire en premier, voir diagramme de séquence) :
   LOGIN;nom;motdepasse
   -> OK;autor     (autor = 0 ou 1)
   -> REFUS
2. Lire une table :
   LISTE;table
   -> OK;ligne|ligne|ligne   (champs d'une ligne séparés par des virgules, clé en premier)
3. Ajouter :
   AJOUT;capteurs;nom_Capteur;emplacement
   AJOUT;mesurandes;lib_Mesure;unite_Mesurandes
   AJOUT;mesure;num_Capteur;num_Mesure;AAAA-MM-JJ HH:MM:SS;valeur
   -> OK;numero_cree
4. Modifier (tous les champs obligatoires, dans le même ordre que AJOUT) :
   MAJ;table;numero;champ1;champ2;...
   -> OK;nombre_de_lignes_modifiees
5. Supprimer :
   SUPPR;table;numero
   -> OK;nombre_de_lignes_supprimees
6. Fin de session :
   FIN
   -> OK

Noms de tables autorisés : capteurs, mesurandes, mesure (en minuscules).
Valeurs décimales avec un point (21.5). Pas de « ; », « , » ou « | » dans les valeurs.

=== Réponses d'erreur du serveur ===
ERR;NON_IDENTIFIE    (commande envoyée avant LOGIN)
ERR;NON_AUTORISE     (autor = 0 et commande AJOUT/MAJ/SUPPR)
ERR;COMMANDE_INCONNUE
ERR;message          (erreur de la base, ex : capteur inexistant)

=== Exemple d'échange ===
-> LOGIN;admin;admin123        <- OK;1
-> AJOUT;capteurs;Capteur temp;Salle B12   <- OK;3
-> LISTE;capteurs              <- OK;2,Capteur temp,Salle B12|3,Capteur temp,Salle B12
-> SUPPR;capteurs;3            <- OK;1
-> FIN                         <- OK

=== Tests ===
Avant que le serveur soit prêt, tester mon programme avec HyperTerminal sur l'autre PC : je lis les messages reçus et je tape les réponses à la main.

=== Git ===
Dépôt : github.com/first-in-command/connexionRS232
Je travaille uniquement sur la branche « Builder ». Ma collègue est sur « Server-Client ». On fusionne dans « main » par pull request, jamais de push direct sur main.