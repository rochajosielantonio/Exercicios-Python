dia = float(input('Quantos dias o carro ficou alugado? '))
km = float(input('Quantos Km foram andados? '))
#Sdia = dia * 60
#Skm = km * 0.15
pagamento = dia * 60 + km * 0.15
print(f'Somando os valores ficou para você pagar o valor de R$ {pagamento:.2f}...')
