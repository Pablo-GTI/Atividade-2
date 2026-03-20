reta1 = float(input("Digite o comprimento da primeira reta: "))
reta2 = float(input("Digite o comprimento da segunda reta: "))
reta3 = float(input("Digite o comprimento da terceira reta: "))


if reta1 + reta2 > reta3 and reta1 + reta3 > reta2 and reta2 + reta3 > reta1:
    print("As retas PODEM formar um triângulo.")
    if reta1 == reta2 == reta3:
        tipo = "Equilátero"
    elif reta1 == reta2 or reta1 == reta3 or reta2 == reta3:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"

    print(f"O triângulo é do tipo: {tipo}")

else:
    print("As retas NÃO podem formar um triângulo.")