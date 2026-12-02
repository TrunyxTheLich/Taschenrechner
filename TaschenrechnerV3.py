eingabe = input("Gib eine Rechnung mit Leerzeichen ein, z. B. 20 + 3 * 2: ")


class Taschenrechner:
    def rechner_add(self, linke_zahl, rechte_zahl):
        return linke_zahl + rechte_zahl

    def rechner_sub(self, linke_zahl, rechte_zahl):
        return linke_zahl - rechte_zahl

    def rechner_mult(self, linke_zahl, rechte_zahl):
        return linke_zahl * rechte_zahl

    def rechner_div(self, linke_zahl, rechte_zahl):
        if rechte_zahl == 0:
            return None
        return linke_zahl / rechte_zahl

    def rechenschritt(self, linke_zahl, rechenzeichen, rechte_zahl):
        match rechenzeichen:
            case "+":
                return self.rechner_add(linke_zahl, rechte_zahl)
            case "-":
                return self.rechner_sub(linke_zahl, rechte_zahl)
            case "*":
                return self.rechner_mult(linke_zahl, rechte_zahl)
            case "/":
                return self.rechner_div(linke_zahl, rechte_zahl)

    def berechnen(self, rechenzahlen, rechenzeichen):
        arbeitszahlen = list(rechenzahlen)
        arbeitszeichen = list(rechenzeichen)

        # Zuerst Multiplikation und Division von links nach rechts.
        position = 0
        while position < len(arbeitszeichen):
            zeichen = arbeitszeichen[position]
            if zeichen in ("*", "/"):
                zwischenergebnis = self.rechenschritt(
                    arbeitszahlen[position],
                    zeichen,
                    arbeitszahlen[position + 1],
                )
                if zwischenergebnis is None:
                    return None

                arbeitszahlen[position] = zwischenergebnis
                del arbeitszahlen[position + 1]
                del arbeitszeichen[position]
                # Nach dem Löschen rückt das nächste Zeichen nach.
            else:
                position += 1

        # Danach Addition und Subtraktion von links nach rechts.
        ergebnis = arbeitszahlen[0]
        for position, zeichen in enumerate(arbeitszeichen):
            ergebnis = self.rechenschritt(
                ergebnis, zeichen, arbeitszahlen[position + 1]
            )
        return ergebnis


def eingabe_aufteilen(teile):
    if len(teile) % 2 == 0:
        return (), (), "Gib eine vollständige Rechnung ein, z. B. 20 + 3 * 2."

    zahlen = []
    rechenzeichen = []

    for position, teil in enumerate(teile):
        if position % 2 == 0:
            zifferntext = teil[1:] if teil.startswith(("+", "-")) else teil
            if zifferntext.isdecimal():
                zahlen.append(int(teil))
            elif "." in zifferntext and zifferntext.replace(".", "", 1).isdecimal():
                zahlen.append(float(teil))
            else:
                return (), (), f"Hier wird eine Zahl erwartet: {teil}"
        else:
            if teil not in ("+", "-", "*", "/"):
                return (), (), f"Unbekanntes Rechenzeichen: {teil}"
            rechenzeichen.append(teil)

    return tuple(zahlen), tuple(rechenzeichen), ""


teile = eingabe.split()
rechenzahlen, rechenzeichen, fehlermeldung = eingabe_aufteilen(teile)

if not fehlermeldung:
    taschenrechner = Taschenrechner()
    ergebnis = taschenrechner.berechnen(rechenzahlen, rechenzeichen)
    if ergebnis is None:
        fehlermeldung = "Teilen durch null ist nicht erlaubt."

if fehlermeldung:
    print(fehlermeldung)
else:
    print(" ".join(teile), "=", ergebnis)
