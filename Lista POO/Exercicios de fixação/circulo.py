

class Circulo:
  def __init__(self, raio):
    self.raio = raio

  def calcular_area(self):
    return 3.14 * (self.raio ** 2)

  def calcular_circunferencia(self):
    return 2 * 3.14 * self.raio

x = Circulo(10)
print(x.calcular_area())
print(f"{x.calcular_circunferencia():.2f}")