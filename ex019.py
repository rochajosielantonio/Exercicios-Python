from random import choice
n1 = input('Digite o nome do Primeiro Aluno: ')
n2 = input('Digite o nome do Segundo Aluno: ')
n3 = input('Digite o nome do Terceiro Aluno: ')
n4 = input('Digite o nome o Quarto Aluno: ')
lista = [n1, n2, n3, n4]
escolha = choice(lista)
print('-'*35)
print(f'O {escolha} foi o Aluno escolhido.')
