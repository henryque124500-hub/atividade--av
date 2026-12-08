nome_produto = input("Digite o nome do produto: ")
quantidade = int(input("Didgite a quantidade: "))
valor_unitario = float(input("Digite o valor: "))

valor_total = valor_unitario * quantidade

print(f"Produto: {nome_produto}")
print(f"Quantidade: {quantidade}")
print(f"Valor unitário: {valor_unitario}")
print(f"Preço total da compra: {valor_total}R$")