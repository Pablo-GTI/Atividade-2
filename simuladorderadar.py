velocidade_carro = int(input("Digite sua Velocidade em Km/h: "))
valor_por_km = 7.00
if velocidade_carro > 80:
    print("Você ultrapassou o limite permitido e será multado em R$7.00 a cada Km acima do limite.")
    km_ultrapassado = velocidade_carro - 80
    multa = km_ultrapassado * valor_por_km
    print(f"Você foi multado em R${multa} por estar acima do limite permitido.")
else :
    print("Boa viagem! Dirija com segurança!")