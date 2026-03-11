# EXERCICIO 01
n1 = float(input("Digite um numero: "))
n2 = float(input("Digite outro numero: "))
if n1 > n2:
    print("O maior numero é", n1)
else:
    print("O maior numero é", n2)

print("\n" + "="*50 + "\n")

# EXERCICIO 02
num = float(input("Digite um valor: "))
if num > 0:
    print("Positivo")
else:
    print("Negativo")

print("\n" + "="*50 + "\n")

# EXERCICIO 03
letra = input("Digite F ou M: ")
if letra == "F":
    print("F - Feminino")
elif letra == "M":
    print("M - Masculino")
else:
    print("Sexo Invalido")

print("\n" + "="*50 + "\n")

# EXERCICIO 04
letra = input("Digite uma letra: ")
if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
    print("Vogal")
else:
    print("Consoante")

print("\n" + "="*50 + "\n")

# EXERCICIO 05
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media == 10:
    print("Aprovado com Distincao")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

print("\n" + "="*50 + "\n")

# EXERCICIO 06
p1 = float(input("Preco do produto 1: R$ "))
p2 = float(input("Preco do produto 2: R$ "))
p3 = float(input("Preco do produto 3: R$ "))
if p1 < p2 and p1 < p3:
    print("Compre o produto 1")
elif p2 < p1 and p2 < p3:
    print("Compre o produto 2")
else:
    print("Compre o produto 3")

print("\n" + "="*50 + "\n")

# EXERCICIO 07
turno = input("Digite M (matutino), V (vespertino) ou N (noturno): ")
if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor Invalido!")

print("\n" + "="*50 + "\n")

# EXERCICIO 08
salario = float(input("Digite o salario: R$ "))
if salario <= 280:
    percentual = 20
    aumento = salario * 0.20
elif salario <= 700:
    percentual = 15
    aumento = salario * 0.15
elif salario <= 1500:
    percentual = 10
    aumento = salario * 0.10
else:
    percentual = 5
    aumento = salario * 0.05
novo_salario = salario + aumento
print("Salario antes: R$", salario)
print("Percentual:", percentual, "%")
print("Aumento: R$", aumento)
print("Novo salario: R$", novo_salario)

print("\n" + "="*50 + "\n")

# EXERCICIO 09
num = int(input("Digite um numero de 1 a 7: "))
if num == 1:
    print("Domingo")
elif num == 2:
    print("Segunda")
elif num == 3:
    print("Terca")
elif num == 4:
    print("Quarta")
elif num == 5:
    print("Quinta")
elif num == 6:
    print("Sexta")
elif num == 7:
    print("Sabado")
else:
    print("Valor invalido")

print("\n" + "="*50 + "\n")

# EXERCICIO 10
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
media = (nota1 + nota2) / 2
if media >= 9:
    conceito = "A"
    situacao = "APROVADO"
elif media >= 7.5:
    conceito = "B"
    situacao = "APROVADO"
elif media >= 6:
    conceito = "C"
    situacao = "APROVADO"
elif media >= 4:
    conceito = "D"
    situacao = "REPROVADO"
else:
    conceito = "E"
    situacao = "REPROVADO"
print("Notas:", nota1, "e", nota2)
print("Media:", media)
print("Conceito:", conceito)
print("Situacao:", situacao)

print("\n" + "="*50 + "\n")

# EXERCICIO 11
import math
a = float(input("Valor de a: "))
if a == 0:
    print("Nao eh equacao do 2 grau")
else:
    b = float(input("Valor de b: "))
    c = float(input("Valor de c: "))
    delta = (b * b) - (4 * a * c)
    if delta < 0:
        print("Nao tem raiz real")
    elif delta == 0:
        x = -b / (2 * a)
        print("So tem uma raiz:", x)
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print("Raizes:", x1, "e", x2)

print("\n" + "="*50 + "\n")

# EXERCICIO 12
print("Responda S ou N")
print()
p1 = input("Telefonou para a vitima? ")
p2 = input("Esteve no local do crime? ")
p3 = input("Mora perto da vitima? ")
p4 = input("Devia para a vitima? ")
p5 = input("Ja trabalhou com a vitima? ")
contador = 0
if p1 == "S":
    contador = contador + 1
if p2 == "S":
    contador = contador + 1
if p3 == "S":
    contador = contador + 1
if p4 == "S":
    contador = contador + 1
if p5 == "S":
    contador = contador + 1
if contador == 2:
    print("Suspeita")
elif contador == 3 or contador == 4:
    print("Cumplice")
elif contador == 5:
    print("Assassino")
else:
    print("Inocente")
