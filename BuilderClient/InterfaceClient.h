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
	TButton *Init;
	TButton *Close;
	TRadioButton *PortOnOff;
	TMemo *ResultSendReceive;
	TComboBox *CommandBox;
	TButton *SendCommand;
	TPanel *Panel;
	TPanel *SettingsButton;
	void __fastcall InitClick(TObject *Sender);
	void __fastcall CloseClick(TObject *Sender);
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
