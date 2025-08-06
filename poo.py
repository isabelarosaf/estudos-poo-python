# linguagem de prog orientada a objetos

""" A POO é um jeito de escrever código organizado, que se inspira em como as coisas funcionam na vida real:
 com objetos que têm características (atributos) e comportamentos (métodos).
 Exemplo simples da vida real:

class	Um molde para criar objetos com os mesmos atributos e comportamentos
Objeto: um cachorro
Características (atributos): nome, raça, idade
Comportamentos (métodos): latir, correr, comer

Usamos class para:
Organizar melhor o código: especialmente quando o sistema começa a crescer.
Reutilizar código com herança (evita duplicação).
Agrupar dados + ações num mesmo lugar (isso ajuda muito na lógica).
Criar objetos independentes, mas com a mesma estrutura.
"""

# classe pessoa
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def saudacao(self):
        return f"Olá, meu nome é {self.nome} e eu tenho {self.idade} anos"

pessoal = Pessoa("alice", 30)
print("nome:", pessoal.nome )
print("idade:", pessoal.idade)
mensagem = pessoal.saudacao()
print(mensagem)

pessoa2 = Pessoa("rodrigo", 30)
mensagem = pessoa2.saudacao()
print(mensagem)

