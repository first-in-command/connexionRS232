//---------------------------------------------------------------------------

#ifndef CodeH
#define CodeH
//---------------------------------------------------------------------------
#include <Classes.hpp>
#include <Controls.hpp>
#include <StdCtrls.hpp>
#include <Forms.hpp>
#include <Menus.hpp>
#include "C_RS232.h"
#include <ExtCtrls.hpp>
//---------------------------------------------------------------------------
class TInterface : public TForm
{
__published:	// Composants gérés par l'EDI
	TGroupBox *ConnexionBox;
	TMemo *ResultConnexion;
	TButton *ConnexionButton;
	TEdit *PasswordEdit;
	TEdit *UserEdit;
	TGroupBox *CommunicationBDD;
	TButton *ButtonSend;
	TButton *Close;
	TButton *Init;
	TEdit *EditSend;
	TRadioButton *PortOnOff;
	TMemo *ResultSendReceive;
	TButton *ButtonReceive;
	TPanel *Indication;
	void __fastcall ConnexionButtonClick(TObject *Sender);
	void __fastcall InitClick(TObject *Sender);
	void __fastcall CloseClick(TObject *Sender);
	void __fastcall ButtonSendClick(TObject *Sender);
	void __fastcall ButtonReceiveClick(TObject *Sender);
	void __fastcall IndicationClick(TObject *Sender);

private:	// Déclarations utilisateur
public:		// Déclarations utilisateur
	__fastcall TInterface(TComponent* Owner);

	CRS232 *LiaisonRS;
};
//---------------------------------------------------------------------------
extern PACKAGE TInterface *Interface;
//---------------------------------------------------------------------------
#endif
