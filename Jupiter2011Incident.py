import time
import serial

# Paramètres de la liaison RS232 (à adapter selon votre appareil)
PORT = "COM1"
BAUDRATE = 9600

try:
  with serial.Serial(
      port=PORT,
      baudrate=BAUDRATE,
      bytesize=serial.EIGHTBITS,  # 8 bits de données
      parity=serial.PARITY_NONE,  # Pas de parité
      stopbits=serial.STOPBITS_ONE,  # 1 bit d'arrêt
      timeout=1,  # Timeout de lecture (1 seconde)
  ) as ser:
    print(
        f"Connexion établie sur {PORT} à {BAUDRATE} bauds. En attente de"
        " données..."
    )
    print("Appuyez sur Ctrl+C pour arrêter.\n")

    # Vide le tampon d'entrée avant de commencer
    ser.reset_input_buffer()

    while True:
      # Vérifie si des données sont disponibles dans le tampon
      if ser.in_waiting > 0:
        # Lit une ligne complète (jusqu'à '\n') et la décode
        donnees = ser.readline().decode("utf-8", errors="replace").strip()
        if donnees:
          print(f"Reçu : {donnees}")

      time.sleep(0.01)  # Petite pause pour éviter de saturer le CPU

except serial.SerialException as e:
  print(f"Erreur d'ouverture ou de communication sur {PORT} : {e}")
except KeyboardInterrupt:
  print("\nArrêt du programme par l'utilisateur.")
