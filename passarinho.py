class Passarinho():
    def som(self):
        print("Piu")
    
class Cachorro():
    def som(self):
        print("Au au")

class Gato():
    def som(self):
        print("Miau miau")

class Vaca():
    def som(self):
        print("Muu")

    def fazer_som(animal):
        animal.som()

p = Passarinho()
c = Cachorro()
g = Gato()
v = Vaca()

fazer_som(p)
fazer_som(c)
fazer_som(g)
fazer_som(v)