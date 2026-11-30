#statt zahl1 und zahl2 trägst du bitte die gewünschten zahlen ein
rechenzahl = (zahl1, zahl2)
#statt operation schreibst du bitte die gewünschte Rechen Operation rein (add, sub, mult, div)
rechenoperation = "operation"

if rechenoperation == "add":
    ergebnis = rechenzahl[0] + rechenzahl[1]
    print(rechenzahl[0], " + ", rechenzahl[1], " = ", ergebnis)
elif rechenoperation == "sub":
    ergebnis = rechenzahl[0] - rechenzahl[1]
    print(rechenzahl[0], " - ", rechenzahl[1], " = ", ergebnis)
elif rechenoperation == "mult":
    ergebnis = rechenzahl[0] * rechenzahl[1]
    print(rechenzahl[0], " * ", rechenzahl[1], " = ", ergebnis)
elif rechenoperation == "div":
    ergebnis = rechenzahl[0] / rechenzahl[1]
    print(rechenzahl[0], " / ", rechenzahl[1], " = ", ergebnis)
else:
    print("Diese Rechenoperation ist mit diesem Taschenrechner nicht möglich")