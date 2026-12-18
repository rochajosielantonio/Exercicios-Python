from datetime import date
atual = date.today().year
nasc = int(input('Qual o seu ano de nascimento? '))
idade = atual - nasc
if idade < 18:
    print(f'Falta {18 - idade} anos para você se alistar!')
elif idade == 18:
    print('Você foi convocado a se alistar ja que tem 18 anos.')
else:
    print(f'Ja passou o tempo de alistamento {idade - 18} anos.')