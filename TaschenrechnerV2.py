# Hier trägst du die gewünschten Zahlen ein.
rechenzahlen = (10, 2)

# Hier wählst du die Rechenoperation (add, sub, mult, div).
rechenoperation = "add"


class Taschenrechner:
    def __init__(self, rechenzahlen):
        self.rechenzahlen = rechenzahlen

    def rechner_add(self):
        erste_zahl, zweite_zahl = self.rechenzahlen
        return erste_zahl + zweite_zahl

    def rechner_sub(self):
        erste_zahl, zweite_zahl = self.rechenzahlen
        return erste_zahl - zweite_zahl

    def rechner_mult(self):
        erste_zahl, zweite_zahl = self.rechenzahlen
        return erste_zahl * zweite_zahl

    def rechner_div(self):
        erste_zahl, zweite_zahl = self.rechenzahlen
        if zweite_zahl == 0:
            return None
        return erste_zahl / zweite_zahl

    def berechnen(self, rechenoperation):
        match rechenoperation:
            case "add":
                return self.rechner_add(), "+", ""
            case "sub":
                return self.rechner_sub(), "-", ""
            case "mult":
                return self.rechner_mult(), "*", ""
            case "div":
                ergebnis = self.rechner_div()
                if ergebnis is None:
                    return None, "/", "Teilen durch null ist nicht erlaubt."
                return ergebnis, "/", ""
            case _:
                return None, "", "Diese Rechenoperation ist mit diesem Taschenrechner nicht möglich"


taschenrechner = Taschenrechner(rechenzahlen)
ergebnis, rechenzeichen, fehlermeldung = taschenrechner.berechnen(rechenoperation)

if fehlermeldung:
    print(fehlermeldung)
else:
    erste_zahl, zweite_zahl = rechenzahlen
    print(erste_zahl, rechenzeichen, zweite_zahl, "=", ergebnis)


