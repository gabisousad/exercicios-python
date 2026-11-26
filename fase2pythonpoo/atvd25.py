#Dia 25: Modelar Livro, Usuario e Biblioteca com empréstimo e devolução
class livro():
      def __init__ (self,titulo,autor ):
            self.titulo = titulo
            self.autor = autor
            self.disponivel = True 
class usuario():
            def __init__(self,nome):
                    self.livros = []
                    self.nome = nome
class biblioteca():
            def __init__(self):
                    self.lista_livrosacervos = []
                    self.lista_livrosusucadastrado = []
            def adicionarlivros(self,livro):
                    self.lista_livrosacervos.append(livro)     
            def cadastrarusuarios(self,usuario):
                    self.lista_livrosusucadastrado.append(usuario)
                    
            def emprestar_livro(self,livro,usuario):
                    if livro.disponivel:
                            livro.disponivel = False
                            usuario.livros.append(livro)
                            print("livro emprestado")
                    else:
                        print("livro indisponivel")
            def devolver_livro(self,livro,usuario):
                    if livro in usuario.livros:
                            usuario.livros.remove(livro)
                            livro.disponivel =True
                            print("devolução concluida")
                    else:
                            print("usuario nao esta com esse livro")
                            
minhabibi = biblioteca()
livro1 = livro("a culpa é das estrelas", "jonh green")
user1 = usuario("gabi")
minhabibi.adicionarlivros(livro1)
minhabibi.cadastrarusuarios(user1)
minhabibi.emprestar_livro(livro1, user1)
minhabibi.emprestar_livro(livro1, user1)
minhabibi.devolver_livro(livro1,user1)

                    

            