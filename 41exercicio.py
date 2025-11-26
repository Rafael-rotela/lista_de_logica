variavel_a = float(input("Digite o coeficiente a: "))
variavel_b = float(input("Digite o coeficiente b: "))
variavel_c = float(input("Digite o coeficiente c: "))

if variavel_a != 0:
    delta = variavel_b**2 - 4 * variavel_a * variavel_c

    # Mostra o valor de delta
    print(f"Delta = {delta}")

    if delta > 0:
        x1 = (-variavel_b + delta**0.5) / (2 * variavel_a)
        x2 = (-variavel_b - delta**0.5) / (2 * variavel_a)
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")

    elif delta == 0:
        x = -variavel_b / (2 * variavel_a)
        print(f"Raiz única: x = {x}")

    else:
        print("Não existe raiz real (delta negativo).")

else:
    print("Isso não é uma equação do segundo grau (a = 0).")