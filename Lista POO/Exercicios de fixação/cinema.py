class Cinema:
    def __init__(self, dia, horário):
        self.dia = dia.lower()
        self.horário = horário.lower()

    # Métodos

    def entrada(self):
        entrada1 = 16 # segunda, terca e quinta 
        entrada2 = 8 # quarta
        entrada3  = 20 # sexta, sabado e domingo
        if self.dia in "segunda" or self.dia == "terça" or self.dia == "terca" or self.dia == "quinta" and self.horário == "manhã" and self.horário and self.horário == "manha":
            print(f"Entrada: {entrada1}")
        else:
          if self.dia == "segunda" or self.dia == "terça" or self.dia == "terca" or self.dia == "quinta" and self.horário == "noite":
            print(f"Valor da Entrada: {entrada1 * 1,5}")
        if self.dia == "quarta":
            print(f"Valor da Entrada: {entrada2}")
        if self.dia == "sexta" or self.dia == "sábado" or self.dia == "sabado" or self.dia == "domingo" and self.horário == "manhã" and self.horário == "manha":
            print(f"Valor da Entrada: {entrada3}")
        else:
            if self.dia == "sexta" or self.dia == "sábado" or self.dia == "sabado" or self.dia == "domingo" and self.horário == "noite":
                print(f"Valor da Entrada: {entrada3 * 1,5}")
        if self.horário != "manhã" or self.horário != "manha" or self.horário != "noite":
            print("Horário inválido")
        if self.dia != "segunda" or self.dia != "terça" or self.dia != "terca" or self.dia != "quarta" or self.dia != "quinta" or self.dia != "sexta" or self.dia != "sábado" or self.dia != "sabado" or self.dia != "domingo":
            print("Dia inválido")


x = Cinema("Segunda", "manhã")
x.entrada()

    

        
            
