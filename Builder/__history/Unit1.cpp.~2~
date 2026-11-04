//---------------------------------------------------------------------------

#include <vcl.h>
#include <windows.h>
#pragma hdrstop

#include "Unit1.h"
//---------------------------------------------------------------------------
#pragma package(smart_init)
#pragma resource "*.dfm"
TForm1 *Form1;
//---------------------------------------------------------------------------
HANDLE hCom = INVALID_HANDLE_VALUE;

bool OuvrirPort(const char* nom)
{
    hCom = CreateFileA(nom, GENERIC_READ | GENERIC_WRITE, 0, NULL,
                       OPEN_EXISTING, 0, NULL);
    if (hCom == INVALID_HANDLE_VALUE) return false;

	DCB dcb;
    ZeroMemory(&dcb, sizeof(dcb));
    dcb.DCBlength = sizeof(DCB);
    GetCommState(hCom, &dcb);
    dcb.BaudRate = CBR_9600;
    dcb.ByteSize = 8;
    dcb.Parity   = NOPARITY;
    dcb.StopBits = ONESTOPBIT;
    SetCommState(hCom, &dcb);

    COMMTIMEOUTS to;
    ZeroMemory(&to, sizeof(to));
    to.ReadIntervalTimeout       = 50;
    to.ReadTotalTimeoutConstant  = 2000;
    to.WriteTotalTimeoutConstant = 1000;
    SetCommTimeouts(hCom, &to);
    return true;
}
__fastcall TForm1::TForm1(TComponent* Owner)
	: TForm(Owner)
{
    if (!OuvrirPort("COM1"))
        Memo1->Lines->Add("Erreur : ouverture de COM1 impossible");
    else
		Memo1->Lines->Add("COM1 ouvert (9600 8N1)");
}
//---------------------------------------------------------------------------

void __fastcall TForm1::Button1Click(TObject *Sender)
{
    if (hCom == INVALID_HANDLE_VALUE) return;

    AnsiString trame = AnsiString(Edit1->Text) + "\n";

    DWORD ecrit;
    for (int i = 1; i <= trame.Length(); i++)
        WriteFile(hCom, &trame[i], 1, &ecrit, NULL);
    Memo1->Lines->Add("Envoyé : " + Edit1->Text);

    AnsiString reponse;
    char c;
    DWORD lu;
    while (ReadFile(hCom, &c, 1, &lu, NULL) && lu == 1)
    {
        if (c == '\n') break;
        reponse += c;
    }
	if (reponse.IsEmpty())
        Memo1->Lines->Add("Pas de réponse (timeout)");
    else
		Memo1->Lines->Add("Reçu : " + reponse);
}
//---------------------------------------------------------------------------
void __fastcall TForm1::FormDestroy(TObject *Sender)
{
	if (hCom != INVALID_HANDLE_VALUE) CloseHandle(hCom);
}
//---------------------------------------------------------------------------
