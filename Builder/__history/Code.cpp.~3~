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
}
//---------------------------------------------------------------------------
void __fastcall TInterface::ConnexionButtonClick(TObject *Sender)
{

	char texte[16];
	std::map<std::string, std::string> userpassword;
	userpassword["user"]="world";
	std::string userinput = UserEdit->Text.t_str();
	std::map<std::string, std::string>::iterator it = userpassword.find(userinput);

	if (it != userpassword.end()) {
		sprintf(texte,"le mot de passe de %s est %s.",userinput,it->second.c_str());
		ResultConnexion->Lines->Text=texte;
	}
	else {
		sprintf(texte,"%s n'est pas un utilisateur valide.",userinput);
		ResultConnexion->Lines->Text=texte;
	}
	//--



}
//---------------------------------------------------------------------------
