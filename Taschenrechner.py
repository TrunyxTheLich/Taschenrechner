#hier trägst du bitte die gewünschten zahlen ein
rechenzahl = (10, 2)
#hier schreibst du bitte die gewünschte Rechen Operation rein (add, sub, mult, div)
rechenoperation = "add"

def rechner_add():
    
    return rechenzahl[0] + rechenzahl[1]
def rechner_sub():
    return rechenzahl[0] - rechenzahl[1]
def rechner_mult():
    return rechenzahl[0] * rechenzahl[1]
def rechner_div():
    return rechenzahl[0] / rechenzahl[1]
def ergebnis_ausgeben():
    print(rechenzahl[0], rechenoperation, rechenzahl[1], "=", ergebnis)

match rechenoperation:
    case "add":
        rechner_add()
        ergebnis = rechner_add()
        rechenoperation = "+"
        ergebnis_ausgeben()
    case "sub":
        rechner_sub()
        ergebnis = rechner_sub()
        rechenoperation = "-"
        ergebnis_ausgeben()
    case "mult":
        rechner_mult()
        ergebnis = rechner_mult()
        rechenoperation = "*"
        ergebnis_ausgeben()
    case "div":
        rechner_div()
        ergebnis = rechner_div()
        rechenoperation = "/"
        ergebnis_ausgeben()
    case _:
        print("Diese Rechenoperation ist mit diesem Taschenrechner nicht möglich")




