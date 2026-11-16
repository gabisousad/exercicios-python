#Dia 21: Tornar o saldo privado (_saldo) e acessar com @property
class ContaBancaria:
    def __init__(self,titular,saldo):
        self.titular = titular
        self._saldo = saldo
    def depositar(self,valor):
        self.valor = valor
        if valor > 0:
            self._saldo += valor
        else:
            print("erro")
    def sacar(self,valor):
        if valor <= self._saldo and valor > 0:
            self._saldo -= valor
        else:
            pass
            print("saldo insuficiente")
    @property
    def saldo(self):
        return self._saldo
    def exibir_saldo(self):
        print(f"Saldo atual de {self.titular}: R$ {self._saldo:.2f}")

conta = ContaBancaria("gabi", 1000)
print(f"Saldo consultado via @property: R$ {conta.saldo:.2f}")
"""conta.exibir_saldo()
conta.sacar(2000)
conta.exibir_saldo
conta.depositar(900)
conta.exibir_saldo()"""
