class ContaBancaria:
    def __init__(self,titular,saldo):
        self.titular = titular
        self.__saldo = saldo
    def depositar(self,valor):
        self.valor = valor
        if valor > 0:
            self.__saldo += valor
        else:
            print("erro")
    def sacar(self,valor):
        if valor <= self.__saldo and valor > 0:
            self.__saldo -= valor
        else:
            pass
            print("saldo insuficiente")
    def exibir_saldo(self):
        print(f"Saldo atual de {self.titular}: R$ {self.__saldo:.2f}")

conta = ContaBancaria("gabi", 1000)
conta.exibir_saldo()
conta.sacar(2000)
conta.exibir_saldo
conta.depositar(900)
conta.exibir_saldo()
