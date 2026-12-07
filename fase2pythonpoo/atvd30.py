#Dia 30: Contar a frequência de cada palavra de um texto com dicionário e imprimir as 5 mais comuns
texto = input("digite um texto: ")
textominusculo = texto.lower()
textocortado = textominusculo.split()
#cria dicionario
contagem = {}
for palavras in textocortado:
#A variável palavras pega o primeiro item da lista do texto cortado
    if palavras in contagem:
        #se palavras agr cortadas estao dentro do dicionario contagem
        contagem[palavras]+=1
        #se tiver add mais uma 
    else:
        #se n tiver adiciona como "um"
        contagem[palavras]=1
print(contagem)
ranking = sorted(contagem.items(), key= lambda item:item[1], reverse= True)
#la transforma o dicionário em uma tabela de classificação ordenada.
# sorted(contagem.items) = Abre o dicionário e transforma cada ficha em uma duplinha (palavra, quantidade) — como ('eu', 2). 
#No Python, a palavra fica na posição 0 e o número fica na posição 1.
#key=lambda item: item[1]: 
#Como cada duplinha tem duas coisas
#(a palavra na posição 0 e a contagem na posição 1), você precisa dizer ao juiz qual critério usar para ordenar. Essa expressão avisa: "Para cada item (duplinha), olhe apenas para o item[1] (o número de repetições), 
# e não para a ordem alfabética da palavra!"
#reverse=True: Por padrão, o sorted() 
#ordena do menor para o maior (1, 2, 3...). O reverse=True inverte isso para ficar do maior para o menor (3, 2, 1...), 
#colocando quem apareceu mais vezes no topo do pódio.
top= ranking[:5]
for palavra, qtd in top:
    print(f"{palavra}: {qtd}")

