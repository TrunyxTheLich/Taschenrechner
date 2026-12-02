class Taschenrechner:
    # Jede Rechenmethode verarbeitet genau zwei Zahlen.
    def rechner_add(self, linke_zahl, rechte_zahl):
        return linke_zahl + rechte_zahl

    def rechner_sub(self, linke_zahl, rechte_zahl):
        return linke_zahl - rechte_zahl

    def rechner_mult(self, linke_zahl, rechte_zahl):
        return linke_zahl * rechte_zahl

    def rechner_div(self, linke_zahl, rechte_zahl):
        # Prüfe den Teiler vor der Rechnung. None bedeutet: kein Ergebnis.
        if rechte_zahl == 0:
            return None
        return linke_zahl / rechte_zahl

    def rechenschritt(self, linke_zahl, rechenzeichen, rechte_zahl):
        # Das Zeichen bestimmt, welche Methode für diesen Schritt aufgerufen wird.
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
        # Kopiere die Tupel in Listen, damit sich Einträge ersetzen und löschen lassen.
        arbeitszahlen = list(rechenzahlen) #list um die Werte zu verändern
        arbeitszeichen = list(rechenzeichen)

        # Zuerst Multiplikation und Division von links nach rechts.
        position = 0
        while position < len(arbeitszeichen):
            zeichen = arbeitszeichen[position]
            if zeichen in ("*", "/"):
                # Die Zahlen links und rechts vom Zeichen stehen bei position und position + 1.
                zwischenergebnis = self.rechenschritt(
                    arbeitszahlen[position],
                    zeichen,
                    arbeitszahlen[position + 1],
                )
                # Gib None bis zum Hauptprogramm weiter, damit es den Fehler ausgeben kann.
                if zwischenergebnis is None:
                    return None

                # Aus [20, 3, 2] mit ['+', '*'] wird hier [20, 6] mit ['+'].
                # Das Ergebnis nimmt den Platz der linken Zahl ein. Rechte Zahl und Zeichen entfallen.
                arbeitszahlen[position] = zwischenergebnis
                del arbeitszahlen[position + 1]
                del arbeitszeichen[position]
                # Nach dem Löschen rückt das nächste Zeichen nach.
            else:
                # Plus und Minus werden im ersten Durchgang übersprungen.
                position += 1

        # Danach Addition und Subtraktion von links nach rechts.
        # Starte mit der ersten Zahl. ergebnis enthält danach die laufende Summe oder Differenz.
        ergebnis = arbeitszahlen[0]
        for position, zeichen in enumerate(arbeitszeichen): #enumerate liefert Position und Wert der Liste
            ergebnis = self.rechenschritt(
                ergebnis, zeichen, arbeitszahlen[position + 1]
            )
        return ergebnis