casa = float(input('Digite o valor da casa:R$ '))
salario = float(input('Digite o seu sálario: R$ '))
anos = int(input('Quantos anos deseja pagar: '))
emprestimo = casa / (anos * 12)
print(f'Sua prestação será de R$ {emprestimo:.2f} reais por mês.')
print('-='*25)
if emprestimo <= salario * 30 / 100:
    print('           | Emprestimo \033[1;32mAprovado\033[m!! |')
else:
    print('           | Emprestimo \033[1;31mNegado\033[m!! |')
print('-='*25)
