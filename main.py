import math
print("Orcamento Solar Hibrido - LT Solucoes")
conta_luz = float(input("Valor da conta de luz (R$): "))
autonomia_horas = float(input("Horas de autonomia desejadas: "))
preco_kwh = 0.90
consumo = conta_luz / preco_kwh
paineis = math.ceil(consumo / 65)
potencia_kwp = paineis * 550 / 1000
inversor_kw = math.ceil(potencia_kwp)
economia = conta_luz - 60
consumo_diario = consumo / 30
bateria_kwh = consumo_diario * (autonomia_horas / 24) * 1.2
baterias = math.ceil(bateria_kwh / 5)
print("Consumo estimado:", round(consumo, 1), "kWh/mes")
print("Paineis de 550W necessarios:", paineis)
print("Potencia do sistema:", round(potencia_kwp, 2), "kWp")
print("Inversor hibrido sugerido:", inversor_kw, "kW")
print("Economia mensal estimada: R$", round(economia, 2))
print("Bateria para", autonomia_horas, "h de autonomia:", round(bateria_kwh, 1), "kWh")
print("Baterias de litio de 5 kWh:", baterias)
