viagem = float(input('Digite O KM rodado na viagem: '))
print(f'Sua viagem tem {viagem} km.')
#preço = viagem * 0.50 if viagem <= 200 else viagem * 0.45
if viagem <= 200:
    preço = viagem * 0.50
else:
    preço = viagem * 0.45
print(f'E o preço dela fica R$ {preço:.2f}.')

