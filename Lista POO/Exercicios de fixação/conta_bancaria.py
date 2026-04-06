class ContaBancaria:
    def __init__(self, nome, numero_da_conta, saldo):
        self.nome = nome
        self.numero_da_conta = numero_da_conta
        self.saldo = saldo
    
    def saque(self, valor):
        if self.saldo > 0 and valor <= self.saldo:
           self.saldo -= valor
           print(f"Você sacou R${valor}, saldo restante: R${self.saldo}")
        else:
            if self.saldo <= 0:
              print("Valor Inválido")
            if self.saldo > 0 and self.saldo < valor:
              print("Valor insuficiente")
            
        

    def deposito(self, valor):
        if valor <= 0:
            print("Valor de depósito inválido")
        else:
            self.saldo += valor
            print(f"Você depositou R${valor}, saldo atual: R${self.saldo}")
    
x = ContaBancaria("Joao", 485, 0)
x.saque(20)         