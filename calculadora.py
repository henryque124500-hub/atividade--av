def calculadora():
    while True:
        print("\n=== Calculadora Simples ===")
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("0. Sair")

        opcao = input("\nEscolha uma operação (0-4): ")

        if opcao == '0':
            print("Encerrando a calculadora...")
            break

        if opcao not in ['1', '2', '3', '4']:
            print("Opção inválida! Tente novamente.")
            continue

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: Por favor, digite apenas números válidos.")
            continue

        if opcao == '1':
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")
        elif opcao == '2':
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")
        elif opcao == '3':
            resultado = num1 * num2
            print(f"Resultado: {num1} * {num2} = {resultado}")
        elif opcao == '4':
            if num2 == 0:
                print("Erro: Não é possível dividir por zero!")
            else:
                resultado = num1 / num2
                print(f"Resultado: {num1} / {num2} = {resultado}")

# Executa o programa
calculadora()