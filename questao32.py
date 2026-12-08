while True:
    senha = input("Digite uma senha: ")

    numero = any(caractere in "0123456789" for caractere in senha)
    tamanho = len(senha) >= 6

    if numero and tamanho:
        print("Senha valida.")
        break

    else:
        print("Senha invalida. Mínimo de 6 caracteres e conter pelo menos um numero.")
