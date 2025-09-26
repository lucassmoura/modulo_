class Animal:
    def __init__(self, nome):
        self.nome = nome
    def emitir_som(self):
        pass
    
class Mamifero(Animal):
    def amamentar(self):
        return f"{self.nome} esta amamentando"

class Ave(Animal):
    def voar(self):
        return f"{self.nome} esta voando."

class Morcego(Mamifero, Ave):
    def emitir_som(self):
        return "Morcego emitem sons ultrassonicos"

morcego = Morcego(nome="Batman")

print("Morcego amamentando:", morcego.nome)
print("Morcego Voando:", morcego.emitir_som())

print("Morcego amamentando:", morcego.amamentar())
print("Morcego Voando:", morcego.voar())