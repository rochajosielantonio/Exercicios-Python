from random import shuffle
n1 = input('Digite o nome do primeiro aluno: ')
n2 = input('Digite o nome do segundo aluno: ')
n3 = input('Digite o nome do terceiro aluno: ')
n4 = input('Digite o nome do quarto aluno: ')
lista = [n1, n2, n3, n4]
shuffle(lista)
print('A ordem de alunos para a apresentação do trabalho será: ')
print(*lista, sep="\n")
#Poderia ser escrito somente o print(lista) porem não estaria o nome um embaixo do outro#
