object Interface: TInterface
  Left = 660
  Top = 187
  Caption = 'Interface'
  ClientHeight = 597
  ClientWidth = 599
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
    Left = 88
    Top = 144
    Width = 417
    Height = 265
    Caption = 'Transmission'
    TabOrder = 0
    object Init: TButton
      Left = 16
      Top = 54
      Width = 75
      Height = 25
      Caption = 'Ouvrir'
      TabOrder = 0
      OnClick = InitClick
    end
    object Close: TButton
      Left = 16
      Top = 102
      Width = 75
      Height = 25
      Caption = 'Fermer'
      TabOrder = 1
      OnClick = CloseClick
    end
    object PortOnOff: TRadioButton
      Left = 48
      Top = 79
      Width = 113
      Height = 17
      Enabled = False
      TabOrder = 2
    end
    object ListenButton: TButton
      Left = 122
      Top = 54
      Width = 185
      Height = 42
      Caption = 'Ecoute'
      TabOrder = 3
      OnClick = ListenButtonClick
    end
    object ResultSendReceive: TMemo
      Left = 122
      Top = 102
      Width = 185
      Height = 89
      ReadOnly = True
      TabOrder = 4
    end
  end
  object Panel: TPanel
    Left = 88
    Top = 48
    Width = 425
    Height = 57
    Caption = 'Serveur'
    Font.Charset = DEFAULT_CHARSET
    Font.Color = clWindowText
    Font.Height = -21
    Font.Name = 'Tahoma'
    Font.Style = [fsBold, fsItalic]
    ParentFont = False
    TabOrder = 1
  end
  object Timer1: TTimer
    Enabled = False
    Interval = 100
    OnTimer = Timer1Timer
    Left = 448
    Top = 240
  end
end
