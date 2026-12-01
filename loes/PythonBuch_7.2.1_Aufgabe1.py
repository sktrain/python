# In den vorherigen Kapiteln hast du die Fakultät in den Aufgaben bereits kennengelernt.
#       n! = n * (n-1) * (n-2) * ... * 2 * 1
#     Definiere eine Funktion fakultaet(zahl), welche die Fakultät von zahl berechnet
#     und als Ergebnis zurückgibt.
#
#     Schreibe nun ein kleines Programm, welches zwei natürliche Zahlen einliest
#     und jeweils deren Fakultät berechnet und ausgibt.

# Berechnung des Produkts natürlicher Zahlen (Fakultaet) via Schleife
def fak(n: int) -> int:
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


# Berechnung des Produkts natürlicher Zahlen (Fakultaet) via Rekursion
# inklusive Fehler-Signalisierung
def fakrek(n: int) -> int:
    if n<1 :
        raise Exception("keine Ganzzahlen < 1 erlaubt")
    elif n == 1:
        return 1
    else:
        return n * fakrek(n-1)



i1 = (int(input("Bitte positive Ganzzahl eingeben: ")))
if i1 < 1:
    print("Fehler: nur positive Ganzzahlen als Eingabe erlaubt!")
else:   # mit Schleifen-Variante
    print("Fakultaet von", i1, "ist", fak(i1))

i2 = (int(input("Bitte positive Ganzzahl eingeben: ")))
if i2 < 1:
    print("Fehler: nur positive Ganzzahlen als Eingabe erlaubt!")
else:   # mit rekursiver Variante
    print("Fakultaet von", i2, "ist", fakrek(i2))

