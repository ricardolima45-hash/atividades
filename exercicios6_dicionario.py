agenda = {}

while True:
    cpf = input("CPF (0 para parar): ")

    if cpf == "0":
        break

    nome = input("Nome: ")
    idade = input("Idade: ")
    telefone = input("Telefone: ")

    agenda[cpf] = [nome, idade, telefone]

for cpf in agenda:
    print(cpf, ":", agenda[cpf][0], "-", agenda[cpf][1], "-", agenda[cpf][2])