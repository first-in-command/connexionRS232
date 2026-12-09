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
    Timer1->Enabled=false;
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
Application->MessageBox(L"Obsolète !!!",L"Erreur",MB_OK);
}
//---------------------------------------------------------------------------
void __fastcall TInterface::ButtonReceiveClick(TObject *Sender)
{
Application->MessageBox(L"Obsolète !!!",L"Erreur",MB_OK);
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
//active le timer !
if (LiaisonRS!=NULL)
	Timer1->Enabled=true;

else
Application->MessageBox(L"Ouvrez un port en premier lieu", L"Erreur", MB_OK);

}
//---------------------------------------------------------------------------


void __fastcall TInterface::Timer1Timer(TObject *Sender)
{
//met le serveur en écoute permanente

char Message[100];
char *Buf_reception;
unsigned int delai=100; //delai d'attente 100ms par defaut (ne pas mettre un temps trop court)
if (LiaisonRS!=NULL) {
	sprintf(Message,"Ecoute toutes les %lf secondes.",(float)delai/1000);
	ResultSendReceive->Text=Message;
	Refresh(); // rafraichissement de l'IHM pour affichage immédiat du message
	Buf_reception=LiaisonRS->RecevoirTrame(delai); // reception de la trame RS232
	ResultSendReceive->Text = Buf_reception; //affiche message recu
	String dir = ExtractFilePath(Application->ExeName);
	String filename =   L"Builderdata.csv";
	String filepath =  dir + filename;
	AnsiString ASrecep = AnsiString(Buf_reception);
	AnsiString trame = ASrecep.SubString(1, ASrecep.Pos(";") - 1);

	//-------------------------COMMANDES-------------------------//
	//LastEx doesnt allow same commands twice in a row - may fix this later (but why would you do this ?) -- seems hard to fix
	//Need to remove a lot of MessageBox
	//------Connexion------
	if (trame=="LOGIN" && LastEx!=ASrecep){
	LastEx=ASrecep;
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
    //Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	if (resultat=="OKConnect ")
	connected=true;
	}//fin LOGIN

	//------Sans permissions------
	else if (!connected && (trame=="LISTE" || trame=="AJOUT" || trame=="MAJ" || trame=="SUPPR") && LastEx!=ASrecep){
	LastEx=ASrecep;
	std::ofstream DataCSV(AnsiString(filepath).c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<"Denied";
	DataCSV.close();
	//legerement stupide
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	}
	//------Lire------
	else if (connected && trame=="LISTE" && LastEx!=ASrecep)  {
	LastEx=ASrecep;
	std::ofstream DataCSV(AnsiString(filepath).c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	//Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	}
	//------Ajouter------
	else if (connected && trame=="AJOUT" && LastEx!=ASrecep)  {
	LastEx=ASrecep;
	std::ofstream DataCSV(AnsiString(filepath).c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	//Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	}
	//------Modifier------
	else if (connected && trame=="MAJ" && LastEx!=ASrecep){
	LastEx=ASrecep;
	std::ofstream DataCSV(AnsiString(filepath).c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	//Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	}
	//------Supprimer------
	else if (connected &&  trame=="SUPPR" && LastEx!=ASrecep){
	LastEx=ASrecep;
	std::ofstream DataCSV(AnsiString(filepath).c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	//Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	}
	//------Terminer------
	else if (trame=="FIN" && LastEx!=ASrecep){
	LastEx=ASrecep;
	std::ofstream DataCSV(filepath.c_str(),std::ios::out | std::ios::trunc);
	DataCSV<<Buf_reception;
	DataCSV.close();
	String pythonfile = L"TransfertCSV.py";;
	String command = "py "+dir+pythonfile;
	_wsystem(command.c_str()); //execute le script python en faisant appel au cmd
	String resultat = TFile::ReadAllText(filepath); //<- donné par l'IA, permet d'ouvrir lire et fermer le fichier en une ligne
	//Emission
	char Buf_emission[100];
	lstrcpy(Buf_emission,resultat.t_str());
	LiaisonRS->EmettreTrame(Buf_emission);
	Timer1->Enabled=false;
	}
	//--------------------
	}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);

}
//---------------------------------------------------------------------------

