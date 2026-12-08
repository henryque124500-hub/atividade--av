aluno = input("Digite o nome do aluno(a): ")
nota = float(input("Digite sua nota (0 a 10): "))

if nota >= 6:
    print(f"Parabéns {aluno}, você foi aprovado(a).")

else:
    print(f"Sinto muito {aluno}, você foi reprovado.")