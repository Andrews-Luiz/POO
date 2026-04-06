class Carro():
    def __init__(self, modelo, cor):
        self.modelo = modelo
        self.cor = cor

    def direcao(self, nome):
        self.nome = nome
        print(f"{self.nome} está dirigindo um {self.modelo} {self.cor}")

usuário1 = Carro("Etios", "Branco")
print(usuário1.direcao("Luiz"))

        