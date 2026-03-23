km_percorridos = 100
dias_alugados = 2

custo_dia_centavos = 6000
custo_km_centavos = 15


total_centavos_dias = dias_alugados * custo_dia_centavos
total_centavos_km = km_percorridos * custo_km_centavos
total_geral_centavos = total_centavos_dias + total_centavos_km


total_reais = total_geral_centavos // 100
resto_centavos = total_geral_centavos % 100


print("Quantidade de KM:", km_percorridos)
print("Quantidade de dias:", dias_alugados)
print("Preço total a pagar: R$", total_reais, ",", resto_centavos)