from datetime import date
atual = date.today().year
nasc = int(input('Qual o seu ano de nascimento? '))
idade = atual - nasc
print(f'''Se você nasceu no ano de \033[34m{nasc}\033[m, você 
tem \033[34m{idade} anos\033[m e atualmente em \033[34m{atual}\033[m ''')
if idade < 18:
    print(f'falta \033[32m{18 - idade} anos\033[m para você se alistar!')
elif idade == 18:
    print('estará convocado a se alistar!!')
else:
    print(f'já passou o tempo de alistamento, \033[33mà {idade - 18} anos\033[m.')
