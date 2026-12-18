from random import randint
from time import sleep
computador = randint(0,5) # O computador vai escolher um número de 0 a 5
print('-=-'*20)
print('Vou pensar em um número de 0 a 5. Tente adivinhar...')
print('-=-'*20)
jogador = int(input('Digite um número de 0 a 5: '))
print('PROCESSANDO...')
sleep(2)
if computador == jogador:
    print('Acertou!')
else:
    print(f'Errou! Meu numero foi {computador}...')
# com a combinação de sleep() que é uma biblioteca da esta parada para pensar no caso eu dei 2 segundos