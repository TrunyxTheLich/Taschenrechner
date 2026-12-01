# Hier trägst du die gewünschten Zahlen ein.
rechenzahlen = (10, 2)

# Hier wählst du die Rechenoperation (add, sub, mult, div).
rechenoperation = "add"


def rechner_add(erste_zahl, zweite_zahl):
    return erste_zahl + zweite_zahl

def rechner_sub(erste_zahl, zweite_zahl):
    return erste_zahl - zweite_zahl

def rechner_mult(erste_zahl, zweite_zahl):
    return erste_zahl * zweite_zahl

def rechner_div(erste_zahl, zweite_zahl):
    return erste_zahl / zweite_zahl

def berechnen_und_ausgeben(erste_zahl, zweite_zahl, rechenoperation):
    match rechenoperation:
        case "add":
            ergebnis = rechner_add(erste_zahl, zweite_zahl)
            rechenzeichen = "+"
        case "sub":
            ergebnis = rechner_sub(erste_zahl, zweite_zahl)
            rechenzeichen = "-"
        case "mult":
            ergebnis = rechner_mult(erste_zahl, zweite_zahl)
            rechenzeichen = "*"
        case "div":
            ergebnis = rechner_div(erste_zahl, zweite_zahl)
            rechenzeichen = "/"
        case _:
            print("Diese Rechenoperation ist mit diesem Taschenrechner nicht möglich")
            return

    print(erste_zahl, rechenzeichen, zweite_zahl, "=", ergebnis)

berechnen_und_ausgeben(rechenzahlen[0], rechenzahlen[1], rechenoperation)
