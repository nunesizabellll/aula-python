kwh_consumido = 600
tipo_instalacao = "R"  

preco_kwh_centavos = 0


if tipo_instalacao == "R":
    if kwh_consumido <= 500:
        preco_kwh_centavos = 40  
    else:
        preco_kwh_centavos = 65  

elif tipo_instalacao == "C":
    if kwh_consumido <= 1000:
        preco_kwh_centavos = 55  
    else:
        preco_kwh_centavos = 60  
elif tipo_instalacao == "I":
    if kwh_consumido <= 5000:
        preco_kwh_centavos = 55  
    else:
        preco_kwh_centavos = 60  
else:
    print("Tipo de instalação inválido!")


if preco_kwh_centavos > 0:
    total_centavos = kwh_consumido * preco_kwh_centavos
    total_reais = total_centavos // 100
    resto_centavos = total_centavos % 100

    
    print("Tipo de instalação:", tipo_instalacao)
    print("Consumo:", kwh_consumido, "kWh")
    print("Preço total a pagar: R$", total_reais, ",", resto_centavos)