from math import hypot
co = float(input('Digite o cumprimento do cateto oposto: '))
ca = float(input('Digite o cumprimento do cateto adjacente: '))
#hi = (co ** 2 + ca ** 2) ** (1/2)
hi = hypot(co, ca)
print(f'A hipotenusa é {hi}.')

