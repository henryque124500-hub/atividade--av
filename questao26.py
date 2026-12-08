caractere = input("Digite uma caracter: ")

letra = "abcdefghijklmnopqrstuvwxyz"
num = ("1,2,3,4,5,6,7,8,9")

if caractere in letra:
    print("Este caracter é uma letra.")

elif caractere in num:
    print("Este caractere é um numero.")

else:
    print("Este caractere é outro simbolo.")