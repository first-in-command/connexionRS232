//------------------------   Classe C_RS232 (Builder6) ----------------------------
//   Classe liaisonRS232 sous windowsXP avec structure DCB  (Builder)
//      et gestion du port avec la gestion de fichier de l'API Windows
//   Auteur C.Tribu & L.Gosse
//   Créé le          25/01/10
//   dernière modif  18/11/2011  Adaptation à Windows 7 64 bits
//
//       - initialisation des paramètres RS232 avec le constructeur de la classe
//       - utilisation de la structure DCB (Builder) pour initialiser les paramètres du port
//       - gestion du port avec la gestion de fichier de l'API Windows
//       - les caractères fin de trame \r=0x0D=CR et(ou) \n=0x0A=LF doivent être présents dans la chaine transmise
//       - le caractère fin de trame \r=0x0D=CR (modifiable dans le constructeur) doit être présent dans la chaine recue
//       - controle du time-out
//---------------------------------------------------------------------------

//-------------  Bibliothèques -----------------------
#include <stdio.h>
#include <ExtCtrls.hpp>

//-------- Declaration de la classe RS232 -------------------------------------
class CRS232
{
   // Variables privées de la classe
   DCB dcb;                //Declaration structure DCB
   HANDLE hcomm;           // permet la gestion du COM (comme Gestion de fichier)
   unsigned long   NbCaractRecus;


   //variables et méthodes publiques
public:
   int etatPort;    //indique l'etat du port

   CRS232(char COM_choisi[6],unsigned long vitesse,unsigned char parite,unsigned char nbreBits,
                                float nbreStop,unsigned char Protocole);  // Constructeur  servant à initialiser la liaison
   unsigned long EmettreTrame(char*);
   char* RecevoirTrame(int delai);
   ~CRS232();                           // Destructeur
};



//-------- Methode Constructeur de la classe RS232 -------------------------
CRS232::CRS232(char COM_choisi[6],unsigned long vitesse,unsigned char parite,unsigned char nbreBits,
                                float nbreStop,unsigned char Protocole)
{
  //création du handle sur le com choisi (Gestion des ports comme des fichiers)
  unsigned char stopBits ;
  stopBits=2*nbreStop-2;   // stopBits=0,1,2 pour 1, 1.5, 2 bits de stop

  hcomm = CreateFile(COM_choisi,GENERIC_READ|GENERIC_WRITE,0,NULL,
                        OPEN_EXISTING,FILE_FLAG_WRITE_THROUGH,NULL);

  if(hcomm != INVALID_HANDLE_VALUE)    // port com choisi = OK
    {
    BuildCommDCB(COM_choisi,&dcb); //initialisation structure dcb avec valeurs par defaut
    // Mise à jour structure dcb
    dcb.BaudRate = vitesse;     //CBR_9600
    dcb.Parity = parite;        //valeur entre 0 et 4 pour no,odd,even,mark,space
    dcb.ByteSize = nbreBits;    // nbre de bits de données, valeur entre 5 et 8
    dcb.StopBits = stopBits;    //valeur 0,1,2 pour 1, 1.5, 2 bits de stop
    dcb.fBinary = 1;            //mode binaire sans controle  de EOF (necessairement =1 avec API Win32)
    // Compléments d'initialisation pour Windows Seven x64
    dcb.fOutxCtsFlow=0;// desactive la surveillance  de CTS
    dcb.fOutxDsrFlow=0;// desactive la surveillance  de DSR
    /* Compléments d'initialisation pour Windows Seven x64 a ajouter si necessaire
    if (parite==0) dcb.fParity=0;else dcb.fParity=1;  // controle de parité
    dcb.fOutX=FALSE;
                   dcb.fInX=FALSE;
    */
    switch(Protocole)
        {
        case 0:  //"AUCUN PROTOCOLE":
           {
           dcb.fDtrControl = DTR_CONTROL_DISABLE;
           dcb.fRtsControl = RTS_CONTROL_DISABLE;
           break;
           }
         case 1: //"RTS/CTS et DTR/DSR":   //  Modifié pour Windows Seven x64
           {
           dcb.fDtrControl = 2;//DTR_CONTROL_ENABLE;
           dcb.fRtsControl = 2;//RTS_CONTROL_ENABLE;
           dcb.fOutxCtsFlow=1; //active CTS
           dcb.fOutxDsrFlow=1; //active DSR
           break;
           }
         case 2://"Xon / Xoff":
           {
           dcb.fOutX=TRUE; // stoppe l'emission sur XOFF et redémare sur XON
           dcb.fInX=TRUE;  //envoi de XOFF si buffer>80%. Envoi XON si buffer < 50%
           break;
           }
        }
    dcb.EvtChar= 0x0d ; // Caractère d'évènement en réception (0x0d=RETURN par exemple)
    SetCommState(hcomm,&dcb); //initialise le COM avec structure dcb.
    etatPort=1;  //signale le succès à l'ouverture du port
    }
  else
    {
    etatPort=0;  //signale le defaut d'ouverture du port
    }
}




//-------- Methode Destructeur de la classe RS232 -------------------------
CRS232::~CRS232()
{
    CloseHandle(hcomm);    //tue le handle
    //ligne supprimée, on affiche le message dans notre code
}


//-------- Methode EmettreTrame de la classe RS232 -------------------------
unsigned long CRS232::EmettreTrame(char* chTrameAEmettre)
{
    //emission gérée par buffer dans windows
    unsigned long nb_caraemettre=strlen(chTrameAEmettre);
    unsigned long nb_car_emis=0;
    WriteFile(hcomm,chTrameAEmettre,nb_caraemettre,&nb_car_emis,0);
    return(nb_car_emis);
}


//-------- Methode RecevoirTrame de la classe RS232 -------------------------
char* CRS232::RecevoirTrame(int delai)
{
     static char chTrameRecue[50];

     //  controle par time out appliqué à ReadFile
     COMMTIMEOUTS Timeout;    //instanciation de la structure  COMMTIMEOUTS (Builder)
     int DureeTimeoutRead = delai; // durée timeout en millisecondes
     Timeout.ReadIntervalTimeout = MAXWORD;
     Timeout.ReadTotalTimeoutMultiplier = 0;
     Timeout.ReadTotalTimeoutConstant = DureeTimeoutRead; // pas de time out = 0
     Timeout.WriteTotalTimeoutMultiplier = 0;
     Timeout.WriteTotalTimeoutConstant = 0;
     SetCommTimeouts(hcomm,&Timeout); // configure le timeout pour le port ouvert

     NbCaractRecus=1;
     unsigned long NbCarMaxi=100;
     ReadFile(hcomm,chTrameRecue,NbCarMaxi,&NbCaractRecus,0);

     //Remplacement du return (fin de trame) par NULL (fin de chaine)
     if(NbCaractRecus!=0)
     {
         NbCaractRecus=NbCaractRecus-1;  //  rang du dernier caractère recu
         chTrameRecue[NbCaractRecus]=0;  //  remplacement du dernier caractère par NULL
     }
     return  chTrameRecue;
}
//--------------------------------------------------------------------------------------
