from datetime import date
atual = date.today().year
nasc = int(input('Qual o seu ano de nascimento? '))
idade = atual - nasc
if idade <= 9:
    print(f'O atleta tem {idade} anos e ira participar da categoria MIRIM.')
elif idade <= 14:
    print(f'O atleta tem {idade} anos e ira participar da categoria INFANTIL.')
elif idade <= 19:
    print(f'O atleta tem {idade} anos e ira participar da categoria JUNIOR.')
elif idade <= 25:
    print(f'O atleta tem {idade} anos e ira participar da categoria SENIOR.')
else:
    print(f'O atleta tem {idade} anos e ira participar da categoria MASTER.')
