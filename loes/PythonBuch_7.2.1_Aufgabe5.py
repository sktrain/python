# Schreibe zwei Funktionen mit folgender Funktionalität:
#
#  a)   dez_to_bin(dezzahl):
#       Die Funktion wandelt die Dezimalzahl dezzahl in die entsprechende Binärzahl um.
#
# b)    bin_to_dez(binzahl):
#       Die Funktion wandelt die Binärzahl binzahl in die # entsprechende Dezimalzahl um.


# generiert die Binärdarstellung als Zeichenkette
def dez_to_bin(dezzahl):
    result = ""
    while (dezzahl > 0):
        if dezzahl %2 != 0:
           result = "1"+result
        else:
           result = "0"+result
        #length -= 1
        dezzahl = dezzahl // 2
    return result


#########################
# Aufruf (Test für die Zahlen von 1 bis 10)
for i in range(1,11):
    print("Binärdarstellung von", i , "ist:", dez_to_bin(i))



# Erwartet die Binärdarstellung als Zeichenkette
def bin_to_dez(binzahl):
    #i = len(binzahl)
    i=0
    result = 0
    k = len(binzahl)-1
    while i < len(binzahl):
        if binzahl[i] == "1":
            result = result + 2**k
        i += 1
        k -= 1
    return result


#########################
# print(bin_to_dez("1010"))
#Aufruf (Test für die Zahlen von 1 bis 10)
for i in range(1,11):
    print(bin_to_dez(dez_to_bin(i)))




