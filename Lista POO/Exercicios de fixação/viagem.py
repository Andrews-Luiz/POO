class Viagem():
    def __init__(self, distancia, horas, minutos):
        self.distancia = distancia
        self.horas = horas
        self.minutos = minutos
    
    def tempo_gasto(self):
        return self.horas + (self.minutos / 60)
    
    def velocidade_media(self):
        return self.distancia / self.tempo_gasto()
    
x = Viagem(10, 1, 50)
print(x.tempo_gasto())
print(x.velocidade_media())
