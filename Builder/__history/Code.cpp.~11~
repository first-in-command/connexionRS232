//---------------------------------------------------------------------------

#include <vcl.h>
#pragma hdrstop
#include <stdio.h>
#include "Code.h"
#include <iostream>
#include <map>
#include <string>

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
char COM_choisi[6]="COM1"; // choix port com
unsigned long vitesse=9600; // vitesse en bauds
unsigned char parite=0; // 0 à 4 (sans, impaire, paire, mark, space)
unsigned char nbreBits=8; // nbre de bits par mot (5 à 8)
float nbreStop=1; // 1 1.5 ou 2
unsigned char protocole=0; // 0-aucun 1-materiel 2-logiciel
char chProtocole [16]=""; // chaine pour informer du choix de protocole
char config[100]=""; // chaine pour informer de la config

LiaisonRS= new CRS232(COM_choisi,vitesse,parite,
					  nbreBits,nbreStop,protocole);//Creation d'un objet dynamique "LiaisonRS"
if (LiaisonRS->etatPort==1)
{
	Application->MessageBox(L"Port Ouvert", NULL, MB_OK);
}
else
{
	Application->MessageBox(L"LIAISON RS error : ne peut ouvrir de handle sur le COM", NULL, MB_OK);
}
}
//---------------------------------------------------------------------------
void __fastcall TInterface::CloseClick(TObject *Sender)
{

	//printf(LiaisonRS->etatPort);
	if (LiaisonRS->etatPort==1) delete LiaisonRS;
	else Application->MessageBox(L"Aucun port ouvert",NULL,MB_OK);
}

//---------------------------------------------------------------------------
void __fastcall TInterface::ConnexionButtonClick(TObject *Sender)
{
	std::map<String, String> userpassword;   //Dictionnaire d'utilisateur mot de passe --temp--
	userpassword[L"hello"] = L"world";
	userpassword[L"admin"] = L"admin";

	String userinput = UserEdit->Text;
	String passwordinput = PasswordEdit->Text;
	std::map<String, String>::iterator it = userpassword.find(userinput);

	if (it != userpassword.end()) {
		if (passwordinput == it->second) {
			ResultConnexion->Lines->Text = "Connecté.";
			Screen->Cursor = crHourGlass;
			Application->ProcessMessages();
			Sleep(1000);
			Screen->Cursor = crDefault;
			//rajouter du contenu une fois la connexion effectuée (déconnexion, ...)
		}
		else {
			ResultConnexion->Lines->Text = L"Mot de passe incorrect.";
		}
	}
	else {
		ResultConnexion->Lines->Text = userinput + L" n'est pas un utilisateur valide.";
	}
}

//---------------------------------------------------------------------------



void __fastcall TInterface::ButtonSendClick(TObject *Sender)
{
	unsigned long nbCharEmis;
	char Buf_emission[100];
	wchar_t message[]=L"Defaut d'émission sur le COM";

	lstrcpy(Buf_emission,EditSend->Text.t_str());
	StrCat(Buf_emission,"\n");
	nbCharEmis=LiaisonRS->EmettreTrame(Buf_emission);


}
//---------------------------------------------------------------------------

