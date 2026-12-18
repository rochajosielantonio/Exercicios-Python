from math import tan, cos, radians, sin
angulo = float(input('Digite o ângolo que você deseja: '))
seno = sin(radians(angulo))
coseno = cos(radians(angulo))
tangente = tan(radians(angulo))
print(f'O SENO do ângulo é {seno:.2f}.')
print(f'O COSSENO do ângulo é {coseno:.2f}')
print(f'A TANGENTE do ângulo é {tangente:.2f}')

