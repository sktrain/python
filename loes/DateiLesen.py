# Bei der Testdatei, die wir in diesem Beispiel
# verwenden werden, handelt es sich um ein Wörterbuch, das in jeder Zeile ein
# englisches Wort und, durch ein Leerzeichen davon getrennt, seine deutsche Übersetzung
# enthält. Die Datei soll woerterbuch.txt heißen:
#
#   Spain Spanien
#   Germany Deutschland
#   Sweden Schweden
#   France Frankreich
#   Italy Italien
#
# Im Programm möchten wir die Daten in dieser Datei so aufbereiten, dass wir später
# in einem Dictionary bequem auf sie zugreifen können. Als kleine Zugabe werden wir
# das Programm noch dahingehend erweitern, dass der Benutzer das Programm nach
# der Übersetzung eines englischen Begriffs fragen kann.

# Das empfohlene Schließen der Datei können wir automatisieren
# statt:

# fobj = open("woerterbuch.txt", "r")
#     # Mache etwas mit fobj
# fobj.close()

# benutzen wir einen sog. Kontext-Manager
# with open("woerterbuch.txt", "r") as fobj:

woerter = {}
with open("woerterbuch.txt", "r") as fobj:
    for line in fobj:
        line = line.strip()
        zuordnung = line.split(" ")
        if len(zuordnung) == 2: # betrachte nur gültige Zeilen
            woerter[zuordnung[0]] = zuordnung[1]
# jetzt ist die Datei wieder geschlossen und das Dictionary aufgebaut

# Nun zur Suche im Dictionary
while True:
    try:
        wort = input("Geben Sie ein Wort ein: ")
        if wort not in woerter:
            raise ValueError
        print("Das deutsche Wort lautet:", woerter[wort])
        break
    except ValueError:
        print("Wort wurde nicht gefunden")
