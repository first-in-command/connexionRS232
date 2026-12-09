object Interface: TInterface
  Left = 411
  Top = 309
  Caption = 'Interface'
  ClientHeight = 613
  ClientWidth = 648
  Color = clBtnFace
  Font.Charset = DEFAULT_CHARSET
  Font.Color = clWindowText
  Font.Height = -11
  Font.Name = 'Tahoma'
  Font.Style = []
  OldCreateOrder = False
  Position = poDesigned
  PixelsPerInch = 96
  TextHeight = 13
  object Transmission: TGroupBox
    Left = 96
    Top = 152
    Width = 457
    Height = 369
    Caption = 'Transmission'
    TabOrder = 0
    object Init: TButton
      Left = 16
      Top = 66
      Width = 75
      Height = 25
      Caption = 'Ouvrir'
      TabOrder = 0
      OnClick = InitClick
    end
    object Close: TButton
      Left = 16
      Top = 120
      Width = 75
      Height = 25
      Caption = 'Fermer'
      TabOrder = 1
      OnClick = CloseClick
    end
    object PortOnOff: TRadioButton
      Left = 48
      Top = 97
      Width = 113
      Height = 17
      Enabled = False
      TabOrder = 2
    end
    object ResultSendReceive: TMemo
      Left = 128
      Top = 122
      Width = 185
      Height = 89
      ReadOnly = True
      TabOrder = 3
    end
    object CommandBox: TComboBox
      Left = 128
      Top = 66
      Width = 106
      Height = 21
      Sorted = True
      TabOrder = 4
      TextHint = 'Commandes'
      Items.Strings = (
        'AJOUT;'
        'FIN;'
        'HELP;'
        'LISTE;'
        'LOGIN;'
        'MAJ;'
        'SUPPR;')
    end
    object SendCommand: TButton
      Left = 240
      Top = 64
      Width = 67
      Height = 25
      Caption = 'Envoyer'
      TabOrder = 5
      OnClick = SendCommandClick
    end
    object SettingsButton: TPanel
      Left = 384
      Top = 365
      Width = 70
      Height = 41
      Caption = 'Param'#232'tres'
      TabOrder = 6
    end
  end
  object Panel: TPanel
    Left = 96
    Top = 48
    Width = 457
    Height = 57
    Caption = 'Client'
    Font.Charset = DEFAULT_CHARSET
    Font.Color = clWindowText
    Font.Height = -21
    Font.Name = 'Tahoma'
    Font.Style = [fsBold, fsItalic]
    ParentFont = False
    TabOrder = 1
  end
end
