valor = float(input("qual foi o valor pago: "))
print("os estados que sao disponiveis MG, SP, RJ, MS")
estado = str(input("digite seu estado de recebibo: ")).lower()

match estado:
    case "mg":
       valor1 = valor * 1.07
       print(f"o valor final será {valor1}")
    case "sp":
        valor2 = valor * 1.12
        print(f"o valor final será{valor2}")
    case "rj":
        print(f"o valor final sera{valor*1.15}")
    case "ms":
        print(f"o valor final sera{valor*1.08}")
    case _:
        print("erro")