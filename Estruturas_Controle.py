numero = float(input("Informe um número: "))        
if numero > 0:
    print("O número é positivo.")
elif numero < 0:
    print("O número é negativo.")
else:
    print("O número é zero.")
#2
idade = int(input("Informe sua idade: "))
if idade >= 18:
    print("Você é maior de idade.")
else:    print("Você é menor de idade.")
#3
idade = int(input("Informe sua idade: "))
if idade <= 11:
    print("Você é uma criança.")
elif idade > 11 and idade <= 17:
    print("Você é um adolescente.")
elif idade > 17 and idade <= 59:
    print("Você é um adulto.")
else:
    print("Você é um idoso.")
#4
numero = int(input("Informe um número: "))
if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
#5
numero1 = float(input("Informe o primeiro número: "))
numero2 = float(input("Informe o segundo número: "))
if numero1 > numero2:
    print("O primeiro número é maior.")
elif numero1 < numero2:
    print("O segundo número é maior.")
else:    print("Os números são iguais.")
#6
numero1 = float(input("Informe o primeiro número: "))
numero2 = float(input("Informe o segundo número: "))
operacao = input("Informe a operação que deseja realizar (+, -, /, *): ")
if operacao == "+":
    resultado = numero1 + numero2
    print("O resultado da soma é:", resultado)
elif operacao == "-":
    resultado = numero1 - numero2
    print("O resultado da subtração é:", resultado)
elif operacao == "/":
    if numero2 != 0:
        resultado = numero1 / numero2
        print("O resultado da divisão é:", resultado)
    else:
        print("Erro: Divisão por zero não é permitida.")
elif operacao == "*":
    resultado = numero1 * numero2
    print("O resultado da multiplicação é:", resultado)
else:
    print("Operação inválida. Por favor, informe uma operação válida (+, -, /, *).")