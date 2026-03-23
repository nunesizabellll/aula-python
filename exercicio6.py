cigarros_por_dia = 20
anos_fumando = 10

total_cigarros = cigarros_por_dia * 365 * anos_fumando

minutos_perdidos = total_cigarros * 10


minutos_por_dia = 1440
dias_perdidos = minutos_perdidos // minutos_por_dia


print("Cigarros por dia:", cigarros_por_dia)
print("Anos fumando:", anos_fumando)
print("Total de dias de vida perdidos:", dias_perdidos)