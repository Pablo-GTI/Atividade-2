peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura ** 2)

if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc <= 25:
    classificacao = "Peso ideal"
elif imc <= 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

print(f"Você está com IMC {imc:.2f} e sua classificação é: {classificacao}")