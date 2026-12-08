num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
opcao = input("Escolha a operação: (+, -, *, /): ")

if opcao == "+":
    rsltd = num1 + num2
    print(f"Resultado: {rsltd}")

elif opcao == "-":
    rsltd = num1 - num2
    print(f"Resultado: {rsltd}")

elif opcao == "*":
    rsltd = num1 * num2
    print(f"Resultado: {rsltd}")

elif opcao == "/":
    rsltd = num1 / num2
    print(f"Resultado: {rsltd}")

else:
    print("Opção invalida.")