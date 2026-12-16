//---------------------------------------------------------------------------

#include <vcl.h>
#pragma hdrstop
#include <stdio.h>
#include "InterfaceServeur.h"
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <SysUtils.hpp>
#include <cstdlib>
#include <ctime>
#include <IOUtils.hpp>
#include <ShellAPI.h>
//---------------------------------------------------------------------------
#pragma package(smart_init)
#pragma resource "*.dfm"
TInterface *Interface;
bool connected = false;
AnsiString LastEx;
//---------------------------------------------------------------------------
__fastcall TInterface::TInterface(TComponent* Owner)
	: TForm(Owner)
{
LiaisonRS = NULL;

}
//---------------------------------------------------------------------------
void __fastcall TInterface::InitClick(TObject *Sender)
{
if (LiaisonRS!=NULL) {
	Application->MessageBox(L"Liaison deja ouverte",L"Etat", MB_OK);

}
else {
char COM_choisi[6]="COM1"; // choix port com
unsigned long vitesse=9600; // vitesse en bauds
unsigned char parite=0; // 0 � 4 (sans, impaire, paire, mark, space)
unsigned char nbreBits=8; // nbre de bits par mot (5 � 8)
float nbreStop=1; // 1 1.5 ou 2
unsigned char protocole=0; // 0-aucun 1-materiel 2-logiciel
char chProtocole [16]=""; // chaine pour informer du choix de protocole
char config[100]=""; // chaine pour informer de la config

LiaisonRS= new CRS232(COM_choisi,vitesse,parite,nbreBits,nbreStop,protocole);//Creation d'un objet dynamique "LiaisonRS"
if (LiaisonRS->etatPort==1)
{

	Application->MessageBox(L"Port Ouvert", L"Etat", MB_OK);
	PortOnOff->Checked=true;
}
else
{
	delete LiaisonRS;
	LiaisonRS=NULL;
	Application->MessageBox(L"LIAISON RS error : ne peut ouvrir de handle sur le COM", L"Erreur", MB_OK);
}
}
}
//---------------------------------------------------------------------------
void __fastcall TInterface::CloseClick(TObject *Sender)
{

if (LiaisonRS!=NULL) {
    Timer1->Enabled=false;
	connected=false;
	delete LiaisonRS;
	LiaisonRS=NULL;
	PortOnOff->Checked=false;
	Application->MessageBox(L"Fermeture du port",L"Etat",MB_OK);
}

else Application->MessageBox(L"Aucun port ouvert",L"Erreur",MB_OK);
}


//---------------------------------------------------------------------------

void __fastcall TInterface::ListenButtonClick(TObject *Sender)
{
//active le timer !
if (LiaisonRS!=NULL)
	Timer1->Enabled=true;

else
Application->MessageBox(L"Ouvrez un port en premier lieu", L"Erreur", MB_OK);

}
//---------------------------------------------------------------------------


void __fastcall TInterface::Timer1Timer(TObject *Sender)
{


//AAAAAAAAAAAAAAAAAAAAAAAAAAA
if (LiaisonRS==NULL) {
	Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
	return;
	}

char Message[100];
char *Buf_reception;
char Buf_emission[100];
unsigned int delai=100; //delai d'attente 100ms par defaut (ne pas mettre un temps trop court)
String dir = ExtractFilePath(Application->ExeName);
String filepath =  dir + L"Builderdata.csv";

sprintf(Message,"Ecoute toutes les %lf secondes.",(float)delai/1000);
ResultSendReceive->Text=Message;
Refresh();

//Reception
Buf_reception=LiaisonRS->RecevoirTrame(delai);
AnsiString ASRecep = AnsiString(Buf_reception);
Buf_reception[0]=0;          // on vide le tampon après l'avoir copié
if (ASRecep=="") return;     // si la copie est vide
//trouver la commande
int positionpv=ASRecep.Pos(";"); //position du ;
AnsiString requete=ASRecep.SubString(1,positionpv-1);
//Bloquer les autres commandes si non connecte
if (connected==false &&  !(requete=="LOGIN" || requete=="HELP")) {
	lstrcpy(Buf_emission,"Denied\n");
	LiaisonRS->EmettreTrame(Buf_emission);
	return;
}

//Ajout dans le fichier
std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
DataCSV<<ASRecep.c_str();
DataCSV.close();
//Execution du script python
String pythonfile = L"TransfertCSV.py";;
String command = "py "+dir+pythonfile;
_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
String resultat = TFile::ReadAllText(filepath);
if (resultat.Trim()=="OKConnect") {
    connected=true;
}
if (resultat.Trim()=="Serveur éteint") {
	ResultSendReceive->Text=resultat;
	connected=false;
	Timer1->Enabled=false;
}
resultat = resultat.SubString(1,49); //pour éviter le débordement, on tronque simplement les caractères en trop
resultat += "\n";

//Emission
lstrcpy(Buf_emission,resultat.t_str());
LiaisonRS->EmettreTrame(Buf_emission);
}