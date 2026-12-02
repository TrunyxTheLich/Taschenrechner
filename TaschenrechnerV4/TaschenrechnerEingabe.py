import TaschenrechnerKlasse as TrK
eingabe = input("Gib eine Rechnung mit Leerzeichen ein, z. B. 20 + 3 * 2: ")

def eingabe_aufteilen(teile):
    # Eine vollständige Eingabe hat eine Zahl mehr als Zeichen und damit ungerade viele Teile.
    # Bei einem Fehler gehen zwei leere Tupel und eine Meldung zurück.
    if len(teile) % 2 == 0:
        return (), (), "Gib eine vollständige Rechnung ein, z. B. 20 + 3 * 2."

    zahlen = []
    rechenzeichen = []

    for position, teil in enumerate(teile):
        # Position 0, 2, 4 usw. enthält eine Zahl. Dazwischen steht jeweils ein Zeichen.
        if position % 2 == 0:
            # Entferne das Vorzeichen nur für die Prüfung. int() und float() lesen den Originaltext.
            zifferntext = teil[1:] if teil.startswith(("+", "-")) else teil
            if zifferntext.isdecimal():
                zahlen.append(int(teil))
            # Für eine Dezimalzahl darf genau ein Punkt vorkommen.
            # Nach dem Entfernen dieses Punkts müssen Ziffern übrig bleiben.
            elif "." in zifferntext and zifferntext.replace(".", "", 1).isdecimal():
                zahlen.append(float(teil))
            else:
                return (), (), f"Hier wird eine Zahl erwartet: {teil}"
        else:
            if teil not in ("+", "-", "*", "/"):
                return (), (), f"Unbekanntes Rechenzeichen: {teil}"
            rechenzeichen.append(teil)

    # Die Listen sammeln die Werte. Zurückgegeben werden zwei Tupel und ein leerer Fehlertext.
    return tuple(zahlen), tuple(rechenzeichen), ""


# Beispiel für split(): "20 + 3 * 2" wird zu ["20", "+", "3", "*", "2"].
teile = eingabe.split()
rechenzahlen, rechenzeichen, fehlermeldung = eingabe_aufteilen(teile)

# Gerechnet wird erst, wenn die Eingabeprüfung erfolgreich war.
if not fehlermeldung:
    taschenrechner = TrK.Taschenrechner()
    ergebnis = taschenrechner.berechnen(rechenzahlen, rechenzeichen)
    if ergebnis is None:
        fehlermeldung = "Teilen durch null ist nicht erlaubt."

# Einer der beiden print-Aufrufe gibt die Meldung oder die vollständige Rechnung aus.
if fehlermeldung:
    print(fehlermeldung)
else:
    # join() setzt die ursprünglichen Eingabeteile mit Leerzeichen wieder zusammen.
    print(" ".join(teile), "=", ergebnis)
