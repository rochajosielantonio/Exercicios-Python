nome = str(input("Digite seu nome completo: "))
maiuscula = nome.upper()
print(maiuscula)

minusculo = nome.lower()
print(minusculo)

letras = len(nome)
spaço = nome.count(' ')
#print(f'Temos {letras} letras contando com espaços.')
teste = letras - spaço
print(f'O nome tem {teste} letras sem espaços')

dividido = nome.split()
primeiro = len(dividido[0])
print(f'Temos {primeiro} no primeiro nome.')



