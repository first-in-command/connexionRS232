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
unsigned char parite=0; // 0 à 4 (sans, impaire, paire, mark, space)
unsigned char nbreBits=8; // nbre de bits par mot (5 à 8)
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

	delete LiaisonRS;
	LiaisonRS=NULL;
	PortOnOff->Checked=false;
	Application->MessageBox(L"Fermeture du port",L"Etat",MB_OK);
}

else Application->MessageBox(L"Aucun port ouvert",L"Erreur",MB_OK);
}

//---------------------------------------------------------------------------

void __fastcall TInterface::ButtonSendClick(TObject *Sender)
{
if (LiaisonRS!=NULL) {

	char Buf_emission[100];
	unsigned long nbCaractEmis;
	wchar_t message[]=L"Defaut d'emission sur le COM !!";

	// Preparation de la chaine envoyee (100 caracteres maxi)
	lstrcpy(Buf_emission,EditSend->Text.t_str());
	//StrCat(Buf_emission,"\r\n");   // ajoute \r = 0x0D =CR et \n=0x0A =LF à la chaine émise
	//StrCat(Buf_emission,"\r");     // ajoute \r = 0x0D =CR à la chaine émise
	StrCat(Buf_emission,"\n");       // ajoute \n=0x0A =LF à la chaine émise

	nbCaractEmis=LiaisonRS->EmettreTrame(Buf_emission)-1; // Appel de la methode EmettreTrame
	ResultSendReceive->Text=nbCaractEmis;
	if(nbCaractEmis==0)   // defaut emission
	{
		//message erreur
		Application->MessageBox(message, NULL, MB_OK);
	}
}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
}
//---------------------------------------------------------------------------
void __fastcall TInterface::ButtonReceiveClick(TObject *Sender)
{
if (LiaisonRS!=NULL) {
	char Message[100];
	char *Buf_reception;
	unsigned int delai=1000; //delai d'attente 100ms par defaut (ne pas mettre un temps trop court)
	sprintf(Message,"attente %.1f secondes d'une trame terminée par return",(float)delai/1000);
	ResultSendReceive->Text=Message;
	Refresh(); // rafraichissement de l'IHM pour affichage immédiat du message
	Buf_reception=LiaisonRS->RecevoirTrame(delai); // reception de la tramme RS232
	int  NbCaractRecus=strlen(Buf_reception);
	if(NbCaractRecus==0)
	{
		strcpy(Buf_reception,"Pas de donnée reçue avant la fin du time-out !! ");
		ResultSendReceive->Text = Buf_reception; //affiche message recu
	}

	else {
	ResultSendReceive->Text = Buf_reception; //affiche message recu
	String dir = ExtractFilePath(Application->ExeName);
	String filename =   L"Builderdata.csv";
	String filepath =  dir + filename;
	std::ofstream DataCSV(filepath.c_str());
	AnsiString ASrecep = AnsiString(Buf_reception);
	AnsiString trame = ASrecep.SubString(1, ASrecep.Pos(";") - 1);

	//modifier pour prendre la première chaine de caractère avant un ;
	//------Connexion------
	if (trame=="LOGIN"){
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de connexion.",L"Etat",MB_OK);
	String pythonexe = L"C:\\Python39\\python.exe";
	String pythonfile = L"TransfertCSV.py";
	String pythonpath = dir+pythonfile;
	ShellExecuteW(NULL, L"open", pythonexe.c_str(), pythonpath.c_str(), NULL, SW_SHOWNORMAL);
	}

	else if (!connected && (trame=="LISTE" || trame=="AJOUT" || trame=="MAJ" || trame=="SUPPR")){
	DataCSV<<"Denied";
	DataCSV.close();
	Application->MessageBox(L"Permissions manquantes.",L"Etat",MB_OK);
	}
	//------Lire------
	else if (connected && trame=="LISTE")  {
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de lecture.",L"Etat",MB_OK);
	}
	//------Ajouter------
	else if (connected && trame=="AJOUT")  {
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête d'ajout.",L"Etat",MB_OK);
	}
	//------Modifier------
	else if (connected && trame=="MAJ"){
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de modification.",L"Etat",MB_OK);
	}
	//------Supprimer------
	else if (connected &&  trame=="SUPPR"){
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de suppression.",L"Etat",MB_OK);
	}
	//--------------------

	}

}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
}

//---------------------------------------------------------------------------

void __fastcall TInterface::ButtonRespondClick(TObject *Sender)
{
String dir = ExtractFilePath(Application->ExeName);
String filename =   L"Builderdata.csv";
String filepath =  dir + filename;
AnsiString contenu = TFile::ReadAllText(filepath);
if (LiaisonRS!=NULL) {

	unsigned long nbCaractEmis;
	wchar_t message[]=L"Defaut d'emission sur le COM !!";

	contenu+="\n";       // ajoute \n=0x0A =LF à la chaine émise
	nbCaractEmis=LiaisonRS->EmettreTrame(contenu.c_str())-1; // Appel de la methode EmettreTrame
	ResultSendReceive->Text=nbCaractEmis;
	if(nbCaractEmis==0)   // defaut emission
	{
		//message erreur
		Application->MessageBox(message, NULL, MB_OK);
	}
}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
}

//---------------------------------------------------------------------------

void __fastcall TInterface::ListenButtonClick(TObject *Sender)
{
//met le serveur en écoute permanente
AnsiString LastEx;
char Message[100];
char *Buf_reception;
unsigned int delai=100; //delai d'attente 100ms par defaut (ne pas mettre un temps trop court)
if (LiaisonRS!=NULL) {
	while(True){ //comme une impression de dysfonctionnement
	sprintf(Message,"Ecoute toutes les %lf secondes.",(float)delai/1000);
	ResultSendReceive->Text=Message;
	Refresh(); // rafraichissement de l'IHM pour affichage immédiat du message
	Buf_reception=LiaisonRS->RecevoirTrame(delai); // reception de la trame RS232
	int  NbCaractRecus=strlen(Buf_reception);
	if(NbCaractRecus==0)
	{
		Application->MessageBox(L"this shouldnt show",L"test",MB_OK);
		strcpy(Buf_reception,"En écoute...");
		ResultSendReceive->Text = Buf_reception; //affiche message recu
	}

	else {
	ResultSendReceive->Text = Buf_reception; //affiche message recu
	String dir = ExtractFilePath(Application->ExeName);
	String filename =   L"Builderdata.csv";
	String filepath =  dir + filename;
	std::ofstream DataCSV(filepath.c_str());
	AnsiString ASrecep = AnsiString(Buf_reception);
	AnsiString trame = ASrecep.SubString(1, ASrecep.Pos(";") - 1);

	//-------------------------COMMANDES-------------------------//
	//check to see if the command isnt already executed (or else stuck) -- LastEx in if conditions
	//------Connexion------
	if (trame=="LOGIN" && LastEx!=trame){
	LastEx=trame;
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de connexion.",L"Etat",MB_OK);
	String pythonexe = L"C:\\Python39\\python.exe";
	String pythonfile = L"TransfertCSV.py";
	String pythonpath = dir+pythonfile;
	ShellExecuteW(NULL, L"open", pythonexe.c_str(), pythonpath.c_str(), NULL, SW_SHOWNORMAL);
	}

	else if (!connected && (trame=="LISTE" || trame=="AJOUT" || trame=="MAJ" || trame=="SUPPR") && LastEx!=trame){
	LastEx=trame;
	DataCSV<<"Denied";
	DataCSV.close();
	Application->MessageBox(L"Permissions manquantes.",L"Etat",MB_OK);
	}
	//------Lire------
	else if (connected && trame=="LISTE" && LastEx!=trame)  {
	LastEx=trame;
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de lecture.",L"Etat",MB_OK);
	}
	//------Ajouter------
	else if (connected && trame=="AJOUT" && LastEx!=trame)  {
	LastEx=trame;
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête d'ajout.",L"Etat",MB_OK);
	}
	//------Modifier------
	else if (connected && trame=="MAJ" && LastEx!=trame){
	LastEx=trame;
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de modification.",L"Etat",MB_OK);
	}
	//------Supprimer------
	else if (connected &&  trame=="SUPPR" && LastEx!=trame){
	LastEx=trame;
	DataCSV<<Buf_reception;
	DataCSV.close();
	Application->MessageBox(L"Envoi de la requête de suppression.",L"Etat",MB_OK);
	}
	//------Terminer------
	else if (trame=="FIN" && LastEx!=trame){
	LastEx=trame;
	break;
	}
	//--------------------
	}
	}//fin while(true)
	Application->MessageBox(L"Fin de transmission",L"Etat",MB_OK);
	}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);


}
//---------------------------------------------------------------------------

