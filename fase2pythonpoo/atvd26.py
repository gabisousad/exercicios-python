class pilha():
    def __init__(self):
        self.itens = []

    def vazio(self):
        if len(self.itens) == 0:
           return True
        else:
            return False
    def push(self,item):
        self.itens.append(item)
    def pop(self):
        if not self.vazio():
            return self.itens.pop()
        else:
            print("pilha vazia")
    def topo(self):
        if not self.vazio():
            return self.itens[-1]
        else:
            print("pilha vazia")
minhapilha = pilha()
minhapilha.push("prato01")
minhapilha.push("prato02")
minhapilha.push("prato03")
print(minhapilha.topo())
print(minhapilha.pop())
print(minhapilha.topo())        