#Criar Carro que contém um Motor (composição); 
#imprimir os dados dos dois
class motor():
    def __init__(self, potenciamotor,combustivel):
        self.potenciamotor = potenciamotor
        self.combustivel = combustivel
class carro():
    def __init__(self,motor,modelo,ano):
            self.motor = motor
            self.modelo = modelo
            self.ano = ano
    def exibir_dados(self):
            print(self.modelo)
            print(self.ano)
            print(self.motor.potenciamotor)
            print(self.motor.combustivel)
potencia_digitada = input("digite potencia motor: ")
combus_digitada = input("digite combustivel: ")
modelo_digitado = input("digite modelo: ")
ano_digitado = input("digite ano: ")
meu_motor = motor(potencia_digitada, combus_digitada)
meu_carro = carro(meu_motor, modelo_digitado, ano_digitado)
meu_carro.exibir_dados()
#carro.exibir_dados(meu_carro)
#Criou a classe motor limpa com __init__.
#Criou a classe carro recebendo o objeto motor no __init__
#(aplicando a Composição).
#Acessou os atributos internos pela cadeia de pontos 
#(self.motor.potenciamotor e self.motor.combustivel).
#Coletou todos os dados dinamicamente com input() 
#instanciou os dois objetos na ordem exata!