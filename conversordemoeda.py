valor = float(input("Digite o valor em reais (R$): "))

print("Escolha a moeda para conversão:")
print("1 - Dólar")
print("2 - Euro")
print("3 - Bitcoin")

opcao = int(input("Digite a opção: "))

if opcao == 1:
    convertido = valor / 5
    print(f"Valor em Dólar: US$ {convertido:.2f}")
elif opcao == 2:
    convertido = valor / 5.5
    print(f"Valor em Euro: € {convertido:.2f}")
elif opcao == 3:
    convertido = valor / 300000
    print(f"Valor em Bitcoin: BTC {convertido:.6f}")
else:
    print("Opção Inválida")