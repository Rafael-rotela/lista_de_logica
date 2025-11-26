informa_salario = float(input("Informe seu sálario: "))
emprestimo = float(input("qual será seu emprestimo: "))

if emprestimo>(0.20*informa_salario):
    print("nao vai ser possivel realizar o emprestimo.")
else:
    print("nao será possivel")