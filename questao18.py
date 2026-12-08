numero1 = int(input("Digite o primeiro numero: "))
numero2 = int(input("Digite o segundo numero: "))
numero3 = int(input("Digite o terceiro numero: "))

if numero1 > (numero2 and numero3):
    print(f"O numero {numero1} é maior que o numero {numero2} e {numero3}")

elif numero2 > (numero1 and numero3):
    print(f"O numero {numero2} é maior que o numero {numero1} e {numero3}")

else: 
    print(f"O numero {numero3} é maior que o numero {numero2} e {numero1}")