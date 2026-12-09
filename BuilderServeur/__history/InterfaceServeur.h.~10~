//---------------------------------------------------------------------------

#ifndef InterfaceServeurH
#define InterfaceServeurH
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
	TEdit *EditSend;
	TButton *Init;
	TButton *Close;
	TRadioButton *PortOnOff;
	TButton *ButtonSend;
	TButton *ButtonReceive;
	TMemo *ResultSendReceive;
	TPanel *Panel;
	TButton *ButtonRespond;
	TButton *ListenButton;
	TTimer *Timer1;
	void __fastcall InitClick(TObject *Sender);
	void __fastcall CloseClick(TObject *Sender);
	void __fastcall ButtonSendClick(TObject *Sender);
	void __fastcall ButtonReceiveClick(TObject *Sender);
	void __fastcall ButtonRespondClick(TObject *Sender);
	void __fastcall ListenButtonClick(TObject *Sender);
	void __fastcall Timer1Timer(TObject *Sender);

private:	// Déclarations utilisateur
public:		// Déclarations utilisateur
	__fastcall TInterface(TComponent* Owner);
	CRS232 *LiaisonRS;
};
//---------------------------------------------------------------------------
extern PACKAGE TInterface *Interface;
extern bool connected;
//---------------------------------------------------------------------------
#endif
