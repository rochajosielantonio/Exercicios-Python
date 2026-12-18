n1 = int(input('Digite um número qualquer: '))
n2 = int(input('Digite outro número qualquer: '))
if n1 > n2:
    print(f'O número {n1} é maior do que o número {n2}.')
elif n1 < n2:
    print(f'O número {n2} é maior do que o número {n1}.')
else:
    print('Os dois números sào iguais.')