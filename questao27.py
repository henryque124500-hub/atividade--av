usuario = input("Digite seu usuario: ")
senha = (input("Digite sua senha: "))

if usuario in ("admin", "user") and senha == "1234":
    print("Acesso permitido.")

else: 
    print("Login e/ou senha incorreta. Tente novamente.")