valor = float(input("Digite o valor da compra: "))

desconto10 = valor * 0.9
desconto20 = valor * 0.8

if valor <= 0:
    print("Valor de compra invalido.")

elif valor <= 100:
    print(f"Valor total da compra: {valor:.2f}, sem desconto.")

elif valor >= 101 and valor <= 500:
    print(f"Valor total da compra com 10% de desconto: {desconto10:.2f}")

elif valor > 500:
    print(f"Valor total da compra com 20% de desconto: {desconto20:.2f}.")

else:
    print("Encerrando o programa...")




