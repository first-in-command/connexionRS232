//---------------------------------------------------------------------------
#include <vcl.h>
#pragma hdrstop
#include <stdio.h>
#include "InterfaceClient.h"
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <SysUtils.hpp>
#include <cstdlib>
#include <ctime>
//---------------------------------------------------------------------------
#pragma package(smart_init)
#pragma resource "*.dfm"
TInterface *Interface;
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
	AnsiString trame = AnsiString(Buf_reception).Trim();
	//-----Connexion------
	if (trame=="OKConnect") {
	Application->MessageBox(L"Connecté",L"Etat",MB_OK);
	}
	if (trame=="NOConnect") {
	Application->MessageBox(L"Mot de passe ou nom d'utilisateur incorrect",L"Etat",MB_OK);
	}
	if (trame=="Denied") {
	Application->MessageBox(L"Vous manquez des permissions nécessaires pour cette commande",L"Etat",MB_OK);
	}
	//-----Lecture------
	//Pas de OKRead, on envoie directement les données
	if (trame=="NORead") {
	Application->MessageBox(L"Impossible de trouver les données spécifiées",L"Etat",MB_OK);
	}
	//-----Edition------
	if (trame=="OKEdit") {
	Application->MessageBox(L"Les données ont été modifiées",L"Etat",MB_OK);
	}
	if (trame=="NOEdit") {
	Application->MessageBox(L"Impossible de modifier les données spécifiées",L"Etat",MB_OK);
	}
	//-----Suppression------
	if (trame=="OKDel") {
	Application->MessageBox(L"Les données ont été supprimées",L"Etat",MB_OK);
	}
	if (trame=="NODel") {
	Application->MessageBox(L"Impossible de supprimer les données spécifiées",L"Etat",MB_OK);
	}
	//-----------------
	}

}
else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
}

//---------------------------------------------------------------------------

void __fastcall TInterface::SendCommandClick(TObject *Sender)  //on va tout mettre ici
{
if (LiaisonRS!=NULL) {

	char Buf_emission[100];
	char *Buf_reception;
	unsigned long nbCaractEmis;
	unsigned int delai=500;
	char Message[100];
	wchar_t message[]=L"Defaut d'emission sur le COM !!";

	// Preparation de la chaine envoyee (100 caracteres maxi)
	lstrcpy(Buf_emission,CommandBox->Text.t_str());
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

	//Reception
	Sleep(1000);
	//dodo (sinon grosses erreurs de synchro)

	sprintf(Message,"attente %.1f secondes d'une trame terminée par return",(float)delai/1000);
	ResultSendReceive->Text=Message;
	Refresh(); // rafraichissement de l'IHM pour affichage immédiat du message

	Buf_reception=LiaisonRS->RecevoirTrame(delai); // reception de la tramme RS232
	int  NbCaractRecus=strlen(Buf_reception);
		if(NbCaractRecus==0)
		{
		strcpy(Buf_reception,"Erreur de transmission. ");
		ResultSendReceive->Text = Buf_reception; //affiche message recu
		}

		else {
		ResultSendReceive->Text = Buf_reception; //affiche message recu
		AnsiString trame = AnsiString(Buf_reception).Trim();
		//-----Connexion------
		if (trame=="OKConnect") {
		Application->MessageBox(L"Connecté",L"Etat",MB_OK);
		}
		if (trame=="NOConnect") {
		Application->MessageBox(L"Mot de passe ou nom d'utilisateur incorrect",L"Etat",MB_OK);
		}
		if (trame=="Denied") {
		Application->MessageBox(L"Vous manquez des permissions nécessaires pour cette commande",L"Etat",MB_OK);
		}
		//-----Lecture------
		//Pas de OKRead, on envoie directement les données
		if (trame=="NORead") {
		Application->MessageBox(L"Impossible de trouver les données spécifiées",L"Etat",MB_OK);
		}
		//-----Edition------
		if (trame=="OKEdit") {
		Application->MessageBox(L"Les données ont été modifiées",L"Etat",MB_OK);
		}
		if (trame=="NOEdit") {
		Application->MessageBox(L"Impossible de modifier les données spécifiées",L"Etat",MB_OK);
		}
		//-----Suppression------
		if (trame=="OKDel") {
		Application->MessageBox(L"Les données ont été supprimées",L"Etat",MB_OK);
		}
		if (trame=="NODel") {
		Application->MessageBox(L"Impossible de supprimer les données spécifiées",L"Etat",MB_OK);
		}
		//-----------------
		}
	}
	else Application->MessageBox(L"Ouvrez un port en premier lieu",L"Erreur",MB_OK);
	}

//---------------------------------------------------------------------------



