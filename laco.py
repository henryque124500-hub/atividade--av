# for mensagem in range(1,11):
#     print(f"contagem: {mensagem}")

# numero = 1

# while numero <=10:
#     print(f"numero: {numero}")
#     numero +=1


# senha=""
# while senha != "python":
#     senha = input("Digite sua senha: ")
#     if senha == 'python':
#         break
#     print("Senha errada. Coloque a senha correta!")

# print("Acesso permitido")

usuario_correto = "Carlos"
senha_correta = "python"

while True:
    usuario = input("Digite seu usuário: ")
    senha = input("Digite sua senha: ")

    if usuario == usuario_correto and senha ==senha_correta:
        print("Login realizado com sucesso!")
        break
    else:
        print("Login e senha incorreta! Tente novamente.")


# else:
#     print("Acesso Negado.Tente novamente")

# texto = "python"
# for letra in texto:
#     print(f"A letra é: {letra}")