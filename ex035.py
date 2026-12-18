c1 = float(input('Digite o primeiro comprimento: '))
c2 = float(input('Digite o segundo comprimento: '))
c3 = float(input('Digite o terceiro comprimento: '))

#Teste Logico
if c1 + c2 > c3 and c1 + c3 > c2 and c2 + c3 > c1:
    print('SIM, pode formar um triangulo.')
else:
    print('NÃO, não pode formar um triangulo.')