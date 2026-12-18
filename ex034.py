salario = float(input('Qual o sálario do funcionário? R$'))
if salario <= 1250:
    aumento = salario + (salario * 15/100)
else:
    aumento = salario + (salario * 10/100)
print(f'O sálario novo do funcionário será de \033[33mR$ {aumento:.2f}\033[m.')