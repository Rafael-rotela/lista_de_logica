lado_a = float(input("Digite o lado A: "))
lado_B = float(input("Digite o lado B: "))
lado_C = float(input("Digite o lado C: "))
#triangulo escaleno lados e angulos diferentes
#triangulos isósceles dois lados com medidas iguais
#tiangulos equilátero angulos iguais a 60 e tres lados iguais
if lado_a<(lado_B+lado_C) or lado_B<(lado_a+lado_C) or lado_C<(lado_B+lado_a):
    print("valores diferentes! ")
    if lado_C == lado_B or lado_B==lado_a or lado_C==lado_a:
        print("suas medidas seram de um triangulos isósceles!") 
    elif lado_a!=lado_B!=lado_C and lado_C!=lado_a!=lado_B:
            print("Os dois lados são diferentes então será um triangulo escaleno.")
    elif lado_a==lado_B==lado_C:
            print("triangulos equilátero")
     
else:
      print("nao é um triangulo")