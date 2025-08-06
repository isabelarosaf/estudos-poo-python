# diferença entre herança comum e multipla:

class Animal: # classe mãe  - herança comum
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        pass


class Mamifero(Animal):  # Subclasses com herança simples
    def amamentar(self):
        return f"{self.nome} está amamentando"
    
class Ave(Animal):       # Subclasses com herança simples
    def voar(self):
        return f"{self.nome} está voando"
""" Mamifero e Ave herdam de Animal.
Isso significa que elas herdam o __init__() e o atributo nome, além de terem 
seus próprios métodos (amamentar() e voar()).
Isso é o que chamamos de herança comum (ou simples): herdar de uma única
classe
"""    

    
class Morcego(Mamifero, Ave): # herença multipla (herda todas as propriedades)
    def emitir_som(self):
        return "Morcegos emitem sons ultrassonicos"

""" 
Com isso, Morcego ganha todos os atributos e métodos das duas classes:
nome (herdado da classe Animal)
amamentar() (de Mamifero)
voar() (de Ave)
E ainda define seu próprio emitir_som()
"""
    
morcego = Morcego(nome="Batman")

# Acessando metódos da classe base 'animal'
print("nome do morecego:", morcego.nome)
print("som do morcego:", morcego.emitir_som())


# Acessando métodos das classes 'mamifero' e classe 'ave'
print("morcego amamentando:", morcego.amamentar())
print("morcego voando:", morcego.voar())





#    > MRO (Method Resolution Order)
"""
MRO (Method Resolution Order) é a ordem em que o Python procura por métodos e 
atributos em uma cadeia de herança.
Quando você chama um método, o Python segue uma ordem definida para decidir 
em qual classe ele vai buscar primeiro esse método.
Essa ordem é especialmente importante quando uma classe herda de múltiplas outras,
pois pode haver métodos com o mesmo nome em mais de uma classe.

Ex usando o código:

Quando você chama um método de um objeto Morcego, o Python segue essa ordem:
Procura na própria classe Morcego
Depois na classe Mamifero
Depois em Ave
Depois em Animal
Por fim, na superclasse base object (toda classe em Python herda disso)

Se dois métodos com o mesmo nome existirem em Mamifero e Ave, o Python usará o de Mamifero primeiro,
 porque vem antes na herança.
"""