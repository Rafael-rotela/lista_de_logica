trabalho_lab = float(input("Insira a primeira nota: "))
avaliacao_semest = float(input("Insira a segunda nota: "))
exame_fim = float(input("Insira a terceira nota: "))

if (0 <= trabalho_lab <= 10) and (0 <= avaliacao_semest <= 10) and (0 <= exame_fim <= 10):
    print("Suas notas são válidas.")
    print("------------------------")

    media = ((trabalho_lab * 2) + (avaliacao_semest * 3) + (exame_fim * 5)) / 10

    if 0 <= media <= 2.9:
        print("Reprovado")
    elif 3 <= media <= 5.9:
        print("De recuperação")
    elif media >= 6:
        print("Aprovado")

else:
    print("Nota inválida")