#Escreva um programa que leia um número inteiro de qualquer valor e
# peça para o usuario escolher qual sera a base de conversão:
# [1] Boleano [2] Octal [3] Hexadecimal
num = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:
[1] converter para BINARIO
[2] converter para OCTAL
[3] converter para HEXADECIMAL''')
opcao = int(input('Sua opção: '))
if opcao == 1:
    print(f'{num} convertido para BINARIO é igual a {bin(num)[2:]}')
elif opcao == 2:
    print(f'{num} convertido em OCTAL é igual a {oct(num)[2:]}')
elif opcao == 3:
    print(f'{num} convertido em HEXADECIMAL é igual a {hex(num)[2:]}')
else:
    print('Opção invalida, tente novamente...')
