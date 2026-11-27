quantidade= int(input("diga a quantidade de notas."))
valor=0
nota=0
maior_nota=0
for n in range(valor):
    nota= float(input("digite sua nota:"))
    soma += nota
    if nota>=0:
        menor_nota=nota
    if nota> maior_nota:
        nota_maior=nota
    if nota> nota_maior:
        nota_maior=nota
    if nota<menor_nota:
        menor_nota=nota
    nota>=6
    aprovados+=1
média= nota/soma
print(f"a média da turma é:"(média))
print(f"a maior nota é:"(maior_nota))
print(f"a maoir nota é:"(maior_nota))
print(f"a maior nota é:"(menor_nota))
print(f"a quantidade de de alunos aprovados é:(aprovados)")
