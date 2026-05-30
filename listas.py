# convidados = ['gustavo','João', 'Felipe','Rafael']
# # print(convidados)
# # print('Primeiro convidado da festa: '+ convidados[0])
# # print(convidados[-2])
# convidados[3] = "laura"
# # print(convidados)

# convidados.append("Emmanuel")
# # print(convidados)

# convidados.insert(0, "Rafael")
# # print(convidados)


# # del convidados[4]
# # print(convidados)

# convidadoRemovido = convidados.pop()
# print(convidados)
# print(convidadoRemovido)

# segundoConvidado = convidados.pop(1)
# # print('Removeu ' + segundoConvidado)
# convidado = "João"
# convidados.remove("João")
# # print(convidados)

# # print(convidado + " não vai a festa, pois esta viajando")

# convidados.sort()
# # print(convidados)
# convidados.sort(reverse=True)
# # print(convidados)
# numero = [4, 7, 3, 98, 53, 2, 1, 3, 5]
# # numero.sort()
# # print(numero)
# numero2 = sorted(numero, reverse=True)
# # print(sorted(numero))
# # print(numero2)
# # print(numero)

# convidados2 = ['gustavo','João', 'Felipe','Rafael']
# convidados2.reverse()
# # print(convidados2)

# numeros2 = list(range(1,10))
# # print(numeros2)
# # print(min(numeros2))
# # print(max(numeros2))
# # print(convidados2[1:3])
# convidados3 = convidados2[:]
# # print(convidados3)

# timesXPessoas = [["José", "Maria", "Tiago", "Pablo", "Luana"],
#                  ["Palmeiras", "Flamengo", "Sport", "Cruzeiro", "São paulo"]
#                  ]
# print(timesXPessoas[0])
# print(timesXPessoas[0][3])
# print(timesXPessoas[1][3])
# # print(len(timesXPessoas))



# numeros = ['1', '2', '4', '8', '16', '32', '64', '128', '256', '512', '1024']
# print(numeros)

# print('N[0]= '+ numeros[0])
# print('N[1]= '+ numeros[1])
# print('N[2]= '+ numeros[2])
# print('N[3]= '+ numeros[3])
# print('N[4]= '+ numeros[4])
# print('N[5]= '+ numeros[5])
# print('N[6]= '+ numeros[6])
# print('N[7]= '+ numeros[7])
# print('N[8]= '+ numeros[8])
# print('N[9]= '+ numeros[9])
# print('N[10]= '+ numeros[10])

num = int(input("digite um numero: "))
numeros = [num]

numeros.append(numeros[0]*2)
numeros.append(numeros[1]*2)
numeros.append(numeros[2]*2)
numeros.append(numeros[3]*2)
numeros.append(numeros[4]*2)
numeros.append(numeros[5]*2)
numeros.append(numeros[6]*2)
numeros.append(numeros[7]*2)
numeros.append(numeros[8]*2)
numeros.append(numeros[9]*2)
numeros.append(numeros[10]*2)
print(numeros)
# n2=[num]
# pos=0
# while pos<=10:
#     n2.append(n2[pos]*2)
#     pos+=1
#     print(n2)

numeros.reverse()
print(numeros)









































































































