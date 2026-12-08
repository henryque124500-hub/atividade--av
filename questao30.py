cargo = input('Digite o cargo ("admin", "editor", "visitante"): ').strip().lower()
acao = input('Digite a ação ("ler", "editar", "excluir"): ').strip().lower()

if cargo =="admin" and acao in ("ler", "editar", "excluir"):
    print("Ação permitida.")

elif cargo == "editor" and acao in ("ler", "editar"):
    print("Ação permitida.")

elif cargo == "visitante" and "acao" in ("ler"):
    print("Ação permitida")

elif cargo not in ("admin", "editor", "visitante") or acao not in ("ler", "editar", "excluir"):
    print("Cargo ou ação invalida.")

else:
    print("Ação negada.")