produto = input('Digite o nome do produto: ')
val = float(input('Digite o valor do produto: '))
des = val - (val * 5 /100)
print(f'O {produto} terá 5% de desconto e ficará {des:.2f} R$, posso fechar seu pedido?')
