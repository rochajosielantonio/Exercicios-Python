aluno = input('Digite o nome do aluno: ')
n1 = float(input('Digite a primeira nota do {}: '.format(aluno)))
n2 = float(input('Digite a segunda nota do {}: '.format(aluno)))
M = (n1+n2)/2
print('A média do {}, foi de {:.1f}.'.format(aluno,M))
