#POO


#Classe Exemplo
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
    def saudacao(self):
        return f"Ola Meu nome é {self.nome} e eu tenho {self.idade} anos"


#Objetos 
pessoa1 = Pessoa("Lucas", 28)
mensagem = pessoa1.saudacao()
print(mensagem)

pessoa2 = Pessoa("Ester", 6)
mensagem = pessoa2.saudacao()
print(mensagem)
