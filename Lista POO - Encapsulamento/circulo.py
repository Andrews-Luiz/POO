class Circulo:
    def __init__(self):
        self.__raio = 0

    def set_raio(self, v): #setter
        self.__raio = v

    def get_raio(self): #getter
        return self.__raio
    
    def calc_area(self):
        return 3,14 * (self.__raio ** 2)
    
    def calc_circunferencia(self):
        return (2 * 3,14) * self.__raio
