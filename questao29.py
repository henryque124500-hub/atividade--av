placa = input("Digite a placa: ")

letra = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numero = "123456789"

if len(placa) == 7 and all(c in letra for c in placa[:3]) and all(c in numero for c in placa[3:]):
    print("Placa válida.")

else:
    print("placa inválida.")

