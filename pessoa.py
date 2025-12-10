class Pessoa():
    def __init__(self, nome):
        self.__nome = nome

    def mostrar_nome(self):
        return self.__nome
    
p = Pessoa("José")
print(p.mostrar_nome())