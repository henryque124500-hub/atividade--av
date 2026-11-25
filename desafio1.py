# 1. Pede a quantidade inicial de produtos no estoque
estoque = int(input("Digite a quantidade inicial de produtos: "))

# Variável para controlar o loop (começa vazia)
comando = ""

# 2. O while continua rodando enquanto o comando for diferente de "sair"
while comando != "sair":
    # Pergunta se quer vender, repor ou sair
    comando = input("Digite 'venda', 'reposicao' ou 'sair': ").lower()
    
    if comando == "venda":
        quantidade = int(input("Quantos produtos foram vendidos? "))
        estoque = estoque - quantidade  # Diminui do estoque
        
    elif comando == "reposicao":
        quantidade = int(input("Quantos produtos foram repostos? "))
        estoque = estoque + quantidade  # Aumenta no estoque
        
    elif comando == "sair":
        print("Encerrando o programa...")
        
    else:
        print("Comando inválido! Tente novamente.")

# 4. Ao sair do while, exibe o saldo final
print(f"O saldo final de produtos no estoque é: {estoque}")