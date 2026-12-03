#Dia 28: Implementar uma fila com classe (enfileirar, desenfileirar)
#essa regra tem uma sigla super famosa: FIFO (First In, First Out — o primeiro a entrar é o primeiro a sair). Ninguém fura a fila no meio, e ninguém passa na frente!
class fila:
    def __init__(self):
        self.itens =[]
    def vazio(self):
        if len(self.itens) == 0:
            return True
        else: 
            return False   
    def enfileiraritem(self,item):
        #ultima pessoa final da fila
        #python add no final
        self.itens.append(item)
    def desinfileirar(self):
        if not self.vazio():
            print("pode chamar!")
            pegaroprimeiro = self.itens.pop(0)
            print(f"Vez de {pegaroprimeiro} sair da fila")
            return pegaroprimeiro
        else:
            print("nao ha ninguem na fila")

minhafila = fila()
minhafila.enfileiraritem("gabi")
print("gabi esta entrando")
minhafila.enfileiraritem("jonathas")
print("jonathas esta entrando")
minhafila.enfileiraritem("jesus") 
print("jesus esta entrando")
minhafila.desinfileirar()
minhafila.desinfileirar()
minhafila.desinfileirar()
minhafila.desinfileirar()
