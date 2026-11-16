#: Percorrer uma lista de animais chamando falar() (polimorfismo)
#Dia 22: Criar Animal e as subclasses Cachorro e Gato, cada uma com falar()
class Animal():
    def __init__(self,nome):
     self.nome = nome
    def falar(self):
       print("esse animal faz som")
class cachorro(Animal):
    def falar(self):
      print(f"a cachorra {self.nome} faz au au ")
class gatinho(Animal):
   def falar(self):
      print(f"o gato {self.nome} faz miau miau ")
class pintinho(Animal):
   def falar(self):
      print(f"o pinto {self.nome} faz piu piu ")

cachorrinho = cachorro("Meg")
cat = gatinho("aurora")
pinto = pintinho("pintinhopiu")
#cachorrinho.falar()
#cat.falar()
#pinto.falar()
#polimorfismo
lista = [cachorrinho,cat, pinto]
for animal in lista:
    animal.falar()
#o seu laço for trata todos os objetos de forma uniforme 
#pelo método em comum (falar())
#e cada classe decide como responder na hora da execução.