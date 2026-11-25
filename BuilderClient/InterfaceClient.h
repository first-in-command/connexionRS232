//---------------------------------------------------------------------------

#ifndef InterfaceClientH
#define InterfaceClientH
//---------------------------------------------------------------------------
#include <Classes.hpp>
#include <Controls.hpp>
#include <StdCtrls.hpp>
#include <Forms.hpp>
#include "C_RS232.h"
#include <ExtCtrls.hpp>
//---------------------------------------------------------------------------
class TInterface : public TForm
{
__published:	// Composants gérés par l'EDI
	TGroupBox *Transmission;
	TGroupBox *Connexion;
	TEdit *EditSend;
	TButton *Init;
	TButton *Close;
	TRadioButton *PortOnOff;
	TButton *ButtonSend;
	TButton *ButtonReceive;
	TMemo *ResultSendReceive;
	TButton *ConnexionButton;
	TEdit *UserEdit;
	TEdit *PasswordEdit;
	TMemo *ResultConnexion;
	TComboBox *CommandBox;
	TButton *SendCommand;
	TPanel *Panel;
	void __fastcall InitClick(TObject *Sender);
	void __fastcall CloseClick(TObject *Sender);
	void __fastcall ButtonSendClick(TObject *Sender);
	void __fastcall ButtonReceiveClick(TObject *Sender);
	void __fastcall ConnexionButtonClick(TObject *Sender);
	void __fastcall SendCommandClick(TObject *Sender);

private:	// Déclarations utilisateur
public:		// Déclarations utilisateur
	__fastcall TInterface(TComponent* Owner);
	CRS232 *LiaisonRS;
};
//---------------------------------------------------------------------------
extern PACKAGE TInterface *Interface;
//---------------------------------------------------------------------------
#endif
