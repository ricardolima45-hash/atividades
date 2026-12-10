
import math

def calcula_area_circulo():
    raio = float(input("Digite o raio: "))
    return 3,14 * raio * raio

def calcula_area_triangulo():
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    return base * altura / 2

def calcula_area_retangulo():
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    return base * altura


while True:
    print("Cálculo das áreas")
    print("1 - Círculo")
    print("2 - Triângulo")
    print("3 - Retângulo")
    print("0 - para sair")

    opcao = int(input("Qual figura deseja calcular a área? "))

    if opcao == 1:
        print("Área:", calcula_area_circulo())

    if opcao == 2:
        print("Área:", calcula_area_triangulo())

    if opcao == 3:
        print("Área:", calcula_area_retangulo())

    if opcao == 0:
        break
