#hier trägst du bitte die gewünschten zahlen ein
rechenzahl = (10, 2)
#hier schreibst du bitte die gewünschte Rechen Operation rein (add, sub, mult, div)
rechenoperation = "add"

def rechner():
    match rechenoperation:
        case "add":
            return rechenzahl[0] + rechenzahl[1]
        case "sub":
            return rechenzahl[0] - rechenzahl[1]
        case "mult":
            return rechenzahl[0] * rechenzahl[1]
        case "div":
            return rechenzahl[0] / rechenzahl[1]
        case _:
            return "Diese Rechenoperation ist mit diesem Taschenrechner nicht möglich"

print(rechner())