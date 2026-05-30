# numeros = [0, 1, 2, 3, 4, 5, 6]

# for num in numeros:
#     print(num)
    
# for num in range(0,7):
#     print(num)
    
# for num in range(1,11):
#     if(num%2 == 0):
#         print(num%2)
   
# for letra in "Ctrl+Play":
#     print(letra)
    
# soma = 0
# numeros = range(1,1000)
# i=0

# while soma<100:
#     soma += numeros[i]
#     i+=1
#     print(soma)

# x = 0
# while x<5:
#     print('valor e x: ',x)
#     print('x ainda é menor dque 5, vamos somar 1')
#     x+=1
    
# else:
#     print('FIM!')
   
   
   
# i=0
# while True:
#        i+=1
#        print(i)
#        if i==6:
#            print('fim')
#            break
       


# while x<1000:
#     x+=1
#     if x%3==0:
#         print(x)
#         soma+=x
#     else:
#         if x%5==0:
#             pass
#         else:
#             print('buscando...')
#             continue
#     if soma>300:
#         print(soma)
#         break



# numero = int(input('digite um numero:'))

# for i in range(0,11):
#     print(i*numero)
    
# numeros = []
# for i in range(0,10):
#     numeros.append(int(input('digite um numero:')))
    
# maiorValor=0
# for num in numeros:
#     if num>maiorValor:
#         maiorValor=num
        
# print(f'O maior numero é {maiorValor} e sua posição é {numeros.index}')

    

# numero = int(input("Digite um número entre 0 e 46: "))

# i=0
# atual = 0
# anterior = 0
# aux=0
# texto=''

# while i<numero:
#     if i==0:
#         texto= texto + ' ' + str(atual)
#     elif atual==0:
#         atual+=1
#         texto= texto + ' ' + str(atual)
#     else:
#         aux=atual
#         atual = atual + anterior
#         anterior=aux
#         texto= texto + ' ' + str(atual)
#     i+=1

# print(texto)


senha = 2002
while True:
    numeros = int(input())
    if numeros==senha:
        print('Acesso Permitido')
        break
    
    elif numeros!=senha:
        print('Senha Invalida')
        











































