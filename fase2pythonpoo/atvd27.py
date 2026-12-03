#resolver parênteses balanceados usando sua pilha
class pilha:
    def __init__(self):
        self.itens=[]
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
def verificaparentese(expressao):
    p = pilha()
    for caractere in expressao:
        if caractere == ("("):
                  p.push("(")
        elif caractere == ")":
            if p.vazio():
                    print("desbalanceada")
                    return False
            else:
                  p.pop()
        
        
    if p.vazio() == True:
            print("esta balanceada")
    else:
            print("desbalanceada")

verificaparentese("(())")
verificaparentese("(()")
verificaparentese("())")
verificaparentese("(())")
verificaparentese("(()")
verificaparentese("(((())))")
verificaparentese("((((())))()()()()()(())))")
         