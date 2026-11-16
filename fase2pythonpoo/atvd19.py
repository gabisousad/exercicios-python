#Criar a classe Pessoa com nome e idade e 
# um método apresentar(); 
# instanciar 3 objetos

class Pessoa: #A Classe (class Pessoa:): 
    #Você criou o "molde" ou a "planta baixa".
    #A partir dela, o Python sabe como qualquer pessoa no seu sistema
    #deve ser estruturada.
    def __init__(self,nome,idade):
        #serve para pegar os dados que chegam de fora e
        #guardar dentro das "gavetas"
        #(atributos) do próprio objeto.
        self.nome = nome
        self.idade = idade
        #Você criou a ação que o objeto sabe executar
    def apresentar(self):
        print(f"ola eu sou {self.nome} e tenho {self.idade} anos")
#você deu vida ao molde! Criou duas pessoas reais na memória do computador.
gabi = Pessoa("gabi",21)
jonathas = Pessoa("jonathas",23)
esther = Pessoa("esther",9)
gabi.apresentar()
jonathas.apresentar()
esther.apresentar()
