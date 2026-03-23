km_percorridos = 200
dias_alugados = 3

preco_dia_centavos = 6000
preco_km_centavos = 15

custo_dias = dias_alugados * preco_dia_centavos
custo_km = km_percorridos * preco_km_centavos
total_centavos = custo_dias + custo_km


total_reais = total_centavos // 100
resto_centavos = total_centavos % 100

print("Dias alugados:", dias_alugados)
print("KM percorridos:", km_percorridos)
print("Valor total a pagar: R$", total_reais, ",", resto_centavos)