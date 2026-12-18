nome = str(input('Digite o seu nome completo: ')).strip().split()
print('Analisando seu nome...')
print(f'Seu 1° nome é: {nome[0]}')
print(f'Seu último nome é: {nome[len(nome)-1]}')