x = input("Qual turno você estuda? ").lower()
pm = x[0]

if pm == "m":
    print("boa tarde")
elif pm == "v":
    print("Bom dia")
elif pm == "n":
    print("boa noite")
else:
    print("Valor inválido")
    