import math
print("Orcamento Solar - LT Solucoes")
conta_luz = float(input("Valor da conta de luz (R$): "))
preco_kwh = 0.90
consumo = conta_luz / preco_kwh
paineis = math.ceil(consumo / 65)
print("Consumo estimado:", round(consumo, 1), "kWh/mes")
print("Paineis de 550W necessarios:", paineis)
