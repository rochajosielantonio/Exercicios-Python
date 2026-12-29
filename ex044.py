'''Exercício Python 44: Elabore um programa que calcule o valor a ser pago
por um produto, considerando o seu preço normal e condição de pagamento:
– à vista dinheiro/cheque: 10% de desconto
– à vista no cartão: 5% de desconto
– em até 2x no cartão: preço formal
– 3x ou mais no cartão: 20% de juros'''
produto = float(input('Qual o valor do Produto? '))
print(f'R$ {produto} reais.')
print('''Qual a forma de pagamento: 
 [1] A vista no Dinheiro, PIX ou Cheque com desconto de 10%.
 [2] Cartão de Debito com desconto de 5%.
 [3] Cartão de Credito sem juros em 2X.
 [4] Cartão de Credito em 3X ou mais com juros de 20%.
 [5] Cancelar a compra.''')
opção = input('Escolha uma opção: ')

if opção == "1":
    print(f'O produto fica R$ {produto - produto * 10 / 100 :.2f} Reais.')
elif opção == "2":
    print(f'O produto fica R$ {produto - produto * 5 / 100 :.2f} Reais.')
elif opção == "3":
    print(f'O produto ficara custando 2X de {produto/2 :.2f} Reais.')
elif opção == '4':
    parcelas = int(input('Quantas parcelas:  '))
    if parcelas >=3:
        print(f'O valor pago será de {parcelas} vezes de R$ {(produto + produto * 20 / 100) / parcelas :.2f} Reais.')
    else:
        print('Valor minimo de parcela para esta opção é 3X.')
elif opção == '5':
    print('Compra cancelada, obrigado.')
else:
    print('Opção invalida!!!')
