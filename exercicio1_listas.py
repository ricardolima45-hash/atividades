lp=[]
li=[]
for i in range(5):
    pergunta=int(input('Digite um número: '))
    if pergunta % 2 == 0:
        lp.append(pergunta)
    else:
        li.append(pergunta)

np=len(lp)
ni=len(li)

print('números pares é', np)
print('números ímpares é', ni)