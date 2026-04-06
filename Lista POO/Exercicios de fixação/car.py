# Esse código é a criação de uma classe

# Em python, você pode manter a classe no mesmo arquivo python, 
# ou separá-las em outro arquivo e importá-las para o principal, como eu fiz
# utilizando o comando From car(nome do arquivo) import Car(nome da classe)

# Classe e atribuições
class Car:
    def __init__(self, modelo, ano, cor, está_a_venda):
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.está_a_venda = está_a_venda

# Métodos(ações) da classe
    def drive(self):
        print(f"Você dirige o {self.modelo} {self.cor}")

    def stop(self):
        print(f"Você para o {self.modelo} {self.cor}")

