menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
=> """

class ContaBancaria:
    def __init__(self, saldo=0.0, limite=500.0, limite_saques=3):
        self.saldo = saldo
        self.limite = limite
        self.extrato = ""
        self.numero_saques = 0
        self.LIMITE_SAQUES = limite_saques

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato += f"Depósito: R$ {valor:.2f}\n"
        else:
            print("Operação falhou! O valor informado é inválido.")

    def sacar(self, valor):
        if valor > self.saldo:
            print("Operação falhou! Você não tem saldo suficiente.")
        elif valor > self.limite:
            print("Operação falhou! O valor do saque excede o limite.")
        elif self.numero_saques >= self.LIMITE_SAQUES:
            print("Operação falhou! Número máximo de saques excedido.")
        elif valor > 0:
            self.saldo -= valor
            self.extrato += f"Saque: R$ {valor:.2f}\n"
            self.numero_saques += 1
        else:
            print("Operação falhou! O valor informado é inválido.")

    def mostrar_extrato(self):
        print("\n================ EXTRATO ================")
        
        if self.extrato == "":
            print("Não foram realizadas movimentações.")
        else:
            print(self.extrato)
        
        print(f"\nSaldo: R$ {self.saldo:.2f}")
        print("==========================================")

# Criando uma conta
conta = ContaBancaria()

# Loop principal do programa
while True:
    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        conta.depositar(valor)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        conta.sacar(valor)

    elif opcao == "e":
        conta.mostrar_extrato()

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente.")