# pilares da programação orientada a objetos

""" existem 4 conceitos fundamentais, são eles: ABSTRAÇÃO, ENCAPSULAMENTO,
HERANÇA E POLIMORFISMO (estratégias de uso, manipulação de classes)
"""



## HERANÇA:

print("\nexemplo de herança") 

class Animal:                          # classe mae
    def __init__(self, nome):
        self.nome = nome

    def andar(self):
        print("o animal {self.nome} andou")
        return

    def emitir_som(self):
        pass

class cachorro(Animal):                 # classe filho
    def emitir_som(self):
        return "au, au"

class gato(Animal):                      # classe filho
    def emitir_som(self):
        return "miau"
    

dog = cachorro(nome="rex")
cat = gato(nome="felix")



# POLIMORFISMO:

"""polimorfismo é a capacidade de diferentes classes usarem
métodos com o mesmo nome, mas que se comportam de forma diferente dependendo 
do tipo do objeto."""

print("\nexemplo de polimorfismo")
animais = [dog, cat]

for animal in animais:
    print(f"{animal.nome} faz: {animal.emitir_som()}")




# ENCAPSULAMENTO:

""" Encapsulamento é o princípio de ocultar os detalhes internos de uma classe, expondo apenas o n
ecessário para o uso externo. Ele ajuda a proteger os dados e a garantir que o objeto seja usado 
corretamente. """

""" Por que usar encapsulamento?
Proteger dados sensíveis (ex: senha, CPF, saldo bancário)
Evitar alterações indevidas
Controlar o acesso e a modificação com métodos específicos
Facilitar manutenção e evolução do código """


print("\nexemplo de encapsulamento: ")
class ContaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo  ## atributo privado (os dois underline deixa privado)

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
   
    def sacar(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor

    def consultar_saldo(self):
        return self.__saldo

conta = ContaBancaria(saldo=1000)
print(f"Saldo da conta bancária: {conta.consultar_saldo()}")
conta.depositar(valor=500)
print(f"Saldo da conta bancária: {conta.consultar_saldo()}")
conta.sacar(valor=200)
print(f"Saldo da conta bancária: {conta.consultar_saldo()}")




# ABSTRAÇÃO

"""Abstração é o princípio de ocultar a complexidade interna de um sistema e expor apenas os comportamentos
 essenciais. Na prática, significa criar estruturas (como classes ou interfaces) que mostram apenas o 
 que é relevante para quem vai usá-las, escondendo os detalhes da implementação."""

"""| Conceito           | Foco principal                                            |
| ------------------ | ------------------------------------------------------------ |
| **Encapsulamento** | **Proteger** os dados (ocultar atributos e métodos internos) |
| **Abstração**      | **Simplificar o uso** do objeto (mostrar só o necessário)    |
"""

"""uma classe abstrata nao possui implementação, ela é só um molde

Ela não pode ser instanciada diretamente.

Ela serve como base para outras classes (que vão herdar dela).

Ela define a estrutura (os métodos que devem existir), mas não implementa os comportamentos.
"""

print("\nExemplo de abstração: ")
from abc import ABC, abstractmethod

#classe abstrata
class veiculo(ABC):

    @abstractmethod   # definir para o interpretador entender que essa é uma classe abstrata.
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass

"""Quando eu for criar uma classe derivada, utilizando essa classe VEICULO, obrigatoriamente essa
classe vai ter que implementar o método ligar/desligar.
Se ela não implementar esse método, essa classe não vai ser possível criá-la.
 é algo diferente da herança, por exemplo.
Então no abstract método ele vai ter justamente essa obrigatoriedade, eu vou ser obrigado
a definir o que essa classe ligar/desligar faz."""


#classe concreta
class Carro(veiculo):
    def __init__(self):
        pass

    def ligar(self):
        return "carro ligado usando a chave"
    
    def desligar(self):
        return "carro desligado usando a chave"

#usando o objeto    
carro_amarelo = Carro()
print(carro_amarelo.ligar())
print(carro_amarelo.desligar())