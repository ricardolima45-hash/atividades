import random

nome1 = input("Digite o primeiro nome: ")
nome2 = input("Digite o segundo nome: ")
nome3 = input("Digite o terceiro nome: ")
nome4 = input("digite o quarto nome: ")
ganhador = random.choice([nome1, nome2, nome3, nome4])

print("O ganhador foi:{}".format(ganhador))