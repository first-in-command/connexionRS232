object Interface: TInterface
  Left = 0
  Top = 0
  Caption = 'Interface'
  ClientHeight = 554
  ClientWidth = 944
  Color = clBtnHighlight
  Font.Charset = DEFAULT_CHARSET
  Font.Color = clWindowText
  Font.Height = -11
  Font.Name = 'Tahoma'
  Font.Style = []
  OldCreateOrder = False
  PixelsPerInch = 96
  TextHeight = 13
  object ConnexionBox: TGroupBox
    Left = 616
    Top = 72
    Width = 202
    Height = 241
    Caption = 'Connexion'
    TabOrder = 0
    object ResultConnexion: TMemo
      Left = 40
      Top = 143
      Width = 121
      Height = 74
      ReadOnly = True
      TabOrder = 0
    end
    object PasswordEdit: TEdit
      Left = 40
      Top = 85
      Width = 121
      Height = 21
      PasswordChar = '*'
      TabOrder = 1
      TextHint = 'Mot de Passe'
    end
    object UserEdit: TEdit
      Left = 40
      Top = 58
      Width = 121
      Height = 21
      TabOrder = 2
      TextHint = 'Utilisateur'
    end
    object ConnexionButton: TButton
      Left = 40
      Top = 112
      Width = 121
      Height = 25
      Caption = 'Connexion'
      TabOrder = 3
      OnClick = ConnexionButtonClick
    end
  end
  object CommunicationBDD: TGroupBox
    Left = 24
    Top = 73
    Width = 569
    Height = 368
    Caption = 'CommunicationBDD'
    TabOrder = 1
    object ButtonSend: TButton
      Left = 303
      Top = 194
      Width = 75
      Height = 23
      Caption = 'Envoyer'
      TabOrder = 0
      OnClick = ButtonSendClick
    end
    object Init: TButton
      Left = 31
      Top = 55
      Width = 75
      Height = 50
      Caption = 'Ouvrir'
      TabOrder = 1
      OnClick = InitClick
    end
    object Close: TButton
      Left = 31
      Top = 128
      Width = 75
      Height = 50
      Caption = 'Fermer'
      TabOrder = 2
      OnClick = CloseClick
    end
    object EditSend: TEdit
      Left = 184
      Top = 195
      Width = 121
      Height = 21
      TabOrder = 3
    end
  end
end
