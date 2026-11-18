//---------------------------------------------------------------------------

#ifndef CodeH
#define CodeH
//---------------------------------------------------------------------------
#include <Classes.hpp>
#include <Controls.hpp>
#include <StdCtrls.hpp>
#include <Forms.hpp>
#include <Menus.hpp>
//---------------------------------------------------------------------------
class TInterface : public TForm
{
__published:	// Composants gérés par l'EDI
	TGroupBox *ConnexionWindow;
	TMemo *ResultConnexion;
	TButton *ConnexionButton;
	TEdit *PasswordEdit;
	TEdit *UserEdit;
	void __fastcall ConnexionButtonClick(TObject *Sender);
private:	// Déclarations utilisateur
public:		// Déclarations utilisateur
	__fastcall TInterface(TComponent* Owner);
};
//---------------------------------------------------------------------------
extern PACKAGE TInterface *Interface;
//---------------------------------------------------------------------------
#endif
