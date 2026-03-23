valor_casa = 180000
salario_mensal = 5000
anos_pagamento = 20


meses_pagamento = anos_pagamento * 12


valor_prestacao = valor_casa // meses_pagamento


limite_prestacao = (salario_mensal * 30) // 100


print("Valor da casa: R$", valor_casa)
print("Salário: R$", salario_mensal)
print("Tempo: ", anos_pagamento, "anos (", meses_pagamento, "meses )")
print("Valor da prestação calculada: R$", valor_prestacao)
print("Limite permitido (30%): R$", limite_prestacao)
print("-" * 30)

if valor_prestacao <= limite_prestacao:
    print("Resultado: EMPRÉSTIMO APROVADO")
else:
    print("Resultado: EMPRÉSTIMO NEGADO")
    print("Motivo: A prestação excede 30% do seu salário.")