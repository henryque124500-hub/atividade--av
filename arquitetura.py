from datetime import datetime

class Cliente:
    """Represemta p titular da conta (Composição)"""

    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf
    
    def __str__(self) -> str:
        return f"{self.nome} (CPF: {self.cpf})"
    
class Conta:
    """Classe base que define a estrutura e regras gerais de uma conta"""

    def __init__(self, numero: int, titular: Cliente, agencia: str = "0001"):
        self.agencia = agencia
        self.numero = numero
        self.titular = titular
        self.saldo = 0.0 #Atributop protegido (encapsulamento)
        self.ativa = True
        self._historico = []

@property
def saldo(self) -> float:
    """Permite leitura do saldo, mas bloqueia atribuição direta"""
    return self._saldo

@property
def ativa(self) -> bool:
    return self._ativa

def encerrar_conta(self) -> bool:
    """Regra: Só permite"""
    if self._saldo != 0:
        print(f"[ERRO] Não é possivel enccerar a conta{self.numero}. Saldo atual: R$ {self.saldo:.2f}")
        return False
    
    self._ativa = False
    self._registrar_historico("Encerrando de conta", 0.0)
    print(f"[OK] Conta {self.numero} encerrada com sucesso.")
    return False

def _registrar_historico(self, tipo: str, valor: float) -> None:
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    self._historico.append({"data": data_hora,"tipo": tipo,"valor": valor})

def depositar(self, valor: float) -> bool:
    if not self._ativa:
        print("[ERRO] Operação negada: o valor do deposito deve ser maior que zero.")
        return False
    self._saldo += valor
    self._registrar_historico("Deposito", valor)
    print(f"[ERRO] Deposito de R$ {valor:.2f} realizado na conta{self.numero}.")
    return True
    