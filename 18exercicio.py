altura = float(input(f"Digite sua altura: "))
sexo = input("qual é teu sexo: ").lower()
inicial = sexo[0]
# inicial = inicial.lower() serviu de nada Otaariooooooooooo

print(inicial)
match inicial:
    case "m":
       resultado = (72.7*altura) - 58
       print(resultado)
    case "f":
        resultado2 = (62.1*altura)-44.7
        print(resultado2) 
    case _:
        print("valor invalidos") 