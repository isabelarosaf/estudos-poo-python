""" tipo especial de função que vai permitir modificar ou estender o comportamento de outras funções.
Adicionar funcionalidades a funções ou métodos que não necessariamente a gente precisa alterar o código 
original dessa função. Então a gente consegue, por exemplo, pegar uma função de autorização que já existe 
e alterar o comportamento dela sem mexer no código original dela
"""


#wrapper:signif: "embrulho" 
#vai em volta da função, permite que se faça coisas antes 
# e depois da função ser chamada 

def meu_decorador(func):
    def wrapper():
        print("Antes da função ser chamada")
        func()
        print("Depois da função ser chamada")
    return wrapper

@meu_decorador
def minha_funcao():
    print("Minha funçao foi chamada")

minha_funcao()


class MeuDecoradorDeClasse:
    def __init__(self, func):
        self.func = func

    def __call__(self):
        print("antes da funcao ser chamada (decorador de classe)")
        self.func()
        print("depois da funcao ser chamada (decorador de classe)")

@MeuDecoradorDeClasse
def segunda_funcao():
    print("Segunda funcao foi chamada")

segunda_funcao()