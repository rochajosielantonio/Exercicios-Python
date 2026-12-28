# Pedidos ao usuario:
c1 = float(input('Digite o primeiro comprimento: '))
c2 = float(input('Digite o segundo comprimento: '))
c3 = float(input('Digite o terceiro comprimento: '))

#Teste Lógico:
if c1 + c2 > c3 and c1 + c3 > c2 and c2 + c3 > c1:
    if c1 == c2 == c3:
        print('Este triangulo é Equilatero.') # 3 lados iguais
    elif c1 == c2 or c1 == c3:
        print('Este triângulo é Isósceles.') # 2 lados iguais e 1 diferente
    elif c1 != c2 != c3 != c1:
        print('Este triângolo é Escaleno.') # 3 lados diferentes
else:
    print('Estas medidas não formão um TRIANGULO.')
