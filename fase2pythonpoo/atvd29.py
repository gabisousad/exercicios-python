# Dia 29: Simular uma fila de atendimento com senhas usando sua fila

#primeiro entra primeiro sai
class fila:
    def __init__(self):
        # Cria uma lista vazia para guardar os itens da fila em ordem de chegada
        self.itens = []

    def vazio(self):
        # Verifica se a fila não tem ninguém (tamanho igual a 0)
        if len(self.itens) == 0:
            return True
        else: 
            return False   

    def enfileiraritem(self, item):
        # Adiciona o novo item no FINAL da lista (como alguém entrando no fim da fila)
        self.itens.append(item)

    def desinfileirar(self):
        # Antes de tirar alguém, confere se a fila NÃO está vazia
        if not self.vazio():
            # Remove e guarda o PRIMEIRO item da lista (posição 0, quem chegou primeiro)
            pegaroprimeiro = self.itens.pop(0)
            # Devolve esse item para quem chamou o método
            return pegaroprimeiro
        else:
            # Se a fila estiver vazia, não faz nada e retorna None silenciosamente
            return None

class Sistsenhas:
    def __init__(self):
        # Cria um objeto da classe 'fila' para gerenciar a ordem das senhas
        self.fila = fila()
        # Começa o contador de senhas em 0 (ainda ninguém tirou senha)
        self.numerodasenha = 0

    def gerarsenha(self):
        # Aumenta o contador em +1 a cada novo cliente que aperta o botão do totem
        self.numerodasenha += 1
        # Formata o texto da senha atual (ex: " senha = 1")
        senha = (f" senha = {self.numerodasenha}")
        # Coloca a senha gerada no final da fila de espera
        self.fila.enfileiraritem(senha)
        # Mostra no totem que a senha foi emitida
        print(f"{senha} emitida")

    def chamarproximo(self):
        # Verifica se ainda existe alguma senha esperando na fila
        if not self.fila.vazio():
            # Tira a primeira senha da fila (a mais antiga) e guarda na variável
            senhachamada = self.fila.desinfileirar()
            # Exibe no painel qual senha está sendo chamada agora
            print(f"Chamando: {senhachamada}")
            print("senha retirada")
        else:
            # Avisa o atendente caso não haja mais ninguém aguardando
            print("nao ha senhas na fila")


sistema = Sistsenhas()
sistema.gerarsenha()
sistema.gerarsenha()
sistema.gerarsenha()
sistema.chamarproximo()
sistema.chamarproximo()
sistema.chamarproximo()
sistema.chamarproximo()