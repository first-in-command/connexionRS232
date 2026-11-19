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
	std::map<String, String> userpassword;
	userpassword[L"hello"] = L"world";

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
			ConnexionBox->Visible = false;
			CommunicationBDDBox->Visible = true;


		}
		else {
			ResultConnexion->Lines->Text = "Mot de passe incorrect.";
		}
	}
	else {
		ResultConnexion->Lines->Text = userinput + L" n'est pas un utilisateur valide.";
	}
}

//---------------------------------------------------------------------------
