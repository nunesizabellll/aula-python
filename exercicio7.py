numero1 = 10
numero2 = 5
operacao = "*"  


if operacao == "+":
    resultado = numero1 + numero2
    print("Operação: Soma")
    print("Resultado:", resultado)

elif operacao == "-":
    resultado = numero1 - numero2
    print("Operação: Subtração")
    print("Resultado:", resultado)

elif operacao == "*":
    resultado = numero1 * numero2
    print("Operação: Multiplicação")
    print("Resultado:", resultado)

elif operacao == "/":
   
    if numero2 != 0:
        resultado = numero1 // numero2
        print("Operação: Divisão Inteira")
        print("Resultado:", resultado)
    else:
        print("Erro: Divisão por zero não é permitida.")

else:
    print("Operação inválida.")