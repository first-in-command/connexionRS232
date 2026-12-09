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
    Height = 385
    Caption = 'Transmission'
    TabOrder = 0
    object EditSend: TEdit
      Left = 130
      Top = 120
      Width = 112
      Height = 21
      TabStop = False
      TabOrder = 0
    end
    object Init: TButton
      Left = 16
      Top = 66
      Width = 75
      Height = 25
      Caption = 'Ouvrir'
      TabOrder = 1
      OnClick = InitClick
    end
    object Close: TButton
      Left = 16
      Top = 120
      Width = 75
      Height = 25
      Caption = 'Fermer'
      TabOrder = 2
      OnClick = CloseClick
    end
    object PortOnOff: TRadioButton
      Left = 48
      Top = 97
      Width = 113
      Height = 17
      Enabled = False
      TabOrder = 3
    end
    object ButtonSend: TButton
      Left = 248
      Top = 118
      Width = 67
      Height = 25
      Caption = 'Envoyer'
      TabOrder = 4
      OnClick = ButtonSendClick
    end
    object ButtonReceive: TButton
      Left = 130
      Top = 178
      Width = 185
      Height = 25
      Caption = 'Reception'
      TabOrder = 5
      OnClick = ButtonReceiveClick
    end
    object ResultSendReceive: TMemo
      Left = 130
      Top = 209
      Width = 185
      Height = 89
      ReadOnly = True
      TabOrder = 6
    end
    object ButtonRespond: TButton
      Left = 130
      Top = 149
      Width = 185
      Height = 25
      Caption = 'R'#233'pondre'
      TabOrder = 7
      OnClick = ButtonRespondClick
    end
    object ListenButton: TButton
      Left = 130
      Top = 66
      Width = 185
      Height = 48
      Caption = 'Ecoute'
      TabOrder = 8
      OnClick = ListenButtonClick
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
