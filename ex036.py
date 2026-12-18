casa = float(input('Digite o valor da casa:'))
salario = float(input('Digite o seu sálario: '))
anos = int(input('Quantos anos deseja pagar: '))
emprestimo = casa / (anos * 12)
print(f'Seu emprestimo foi R$ {emprestimo:.2f}.')
if emprestimo < salario * 30 / 100:
    print('Emprestimo aprovado')
else:
    print('Emprestimo negado')