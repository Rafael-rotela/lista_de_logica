horas = float(input("quantas horas vc trabalha: "))
salario = horas * 40.5
print(salario)
if salario >= 2500:
    print(f"seu salario liquido é {salario -(salario*0.11)}")
else:
    print(f"sem imposto {salario}")