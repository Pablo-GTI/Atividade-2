usuario = input("Digite o nome de usuário: ")
senha = input("Digite a senha: ")

if usuario == "admin" and senha == "python123":
    print("Acesso concedido")
elif usuario == "admin" and senha != "python123":
    print("Senha incorreta")
else:
    print("Usuário não encontrado")