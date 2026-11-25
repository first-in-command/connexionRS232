object Interface: TInterface
  Left = 0
  Top = 0
  Caption = 'Interface'
  ClientHeight = 499
  ClientWidth = 875
  Color = clBtnText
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
    Top = 101
    Width = 234
    Height = 368
    Caption = 'Connexion'
    Color = clBtnHighlight
    ParentBackground = False
    ParentColor = False
    TabOrder = 0
    object ResultConnexion: TMemo
      Left = 40
      Top = 200
      Width = 153
      Height = 106
      ReadOnly = True
      TabOrder = 0
    end
    object PasswordEdit: TEdit
      Left = 40
      Top = 109
      Width = 153
      Height = 21
      PasswordChar = '*'
      TabOrder = 1
      TextHint = 'Mot de Passe'
    end
    object UserEdit: TEdit
      Left = 40
      Top = 69
      Width = 153
      Height = 21
      TabOrder = 2
      TextHint = 'Utilisateur'
    end
    object ConnexionButton: TButton
      Left = 40
      Top = 146
      Width = 153
      Height = 25
      Caption = 'Connexion'
      TabOrder = 3
      OnClick = ConnexionButtonClick
    end
  end
  object CommunicationBDD: TGroupBox
    Left = 24
    Top = 101
    Width = 569
    Height = 368
    Caption = 'CommunicationBDD'
    Color = clBtnHighlight
    ParentBackground = False
    ParentColor = False
    TabOrder = 1
    object ButtonSend: TButton
      Left = 303
      Top = 55
      Width = 75
      Height = 24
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
      Top = 134
      Width = 75
      Height = 50
      Caption = 'Fermer'
      TabOrder = 2
      OnClick = CloseClick
    end
    object EditSend: TEdit
      Left = 184
      Top = 56
      Width = 121
      Height = 21
      TabOrder = 3
    end
    object PortOnOff: TRadioButton
      Left = 63
      Top = 111
      Width = 113
      Height = 17
      Enabled = False
      TabOrder = 4
    end
    object ResultSendReceive: TMemo
      Left = 31
      Top = 240
      Width = 506
      Height = 81
      ReadOnly = True
      TabOrder = 5
    end
    object ButtonReceive: TButton
      Left = 240
      Top = 129
      Width = 75
      Height = 50
      Caption = 'Recevoir'
      TabOrder = 6
      OnClick = ButtonReceiveClick
    end
  end
  object Indication: TPanel
    Left = 24
    Top = 40
    Width = 826
    Height = 41
    Caption = 'Serveur'
    Font.Charset = DEFAULT_CHARSET
    Font.Color = clWhite
    Font.Height = -19
    Font.Name = 'Tahoma'
    Font.Style = [fsBold, fsItalic]
    ParentFont = False
    TabOrder = 2
  end
  object CreateFileButton: TButton
    Left = 438
    Top = 256
    Width = 123
    Height = 61
    Caption = 'CreateFileButton'
    TabOrder = 3
  end
end
