pessoas = {}
menores = {}

while True:
    cpf = input("Digite o CPF (0 para parar): ")

    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoas[cpf] = [nome, idade]

for cpf in pessoas:
    if pessoas[cpf][1] < 18:
        menores[cpf] = pessoas[cpf]

for cpf in menores:
    del pessoas[cpf]

print("Pessoas maiores de 18 anos:")
print(pessoas)

print("Pessoas menores de 18 anos:")
print(menores)