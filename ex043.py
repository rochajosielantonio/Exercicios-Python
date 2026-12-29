peso = float(input('Digite o seu peso em kg: '))
altura = float(input('Digite sua altura em metros: ')) # Tem que digitar exemplo 1.80 e nao 180
imc = peso / (altura ** 2)
if imc < 18.5:
    print(f'Seu IMC é de {imc:.1f} e você esta Abaixo do Peso.')
elif imc >= 18.5 and imc < 25: # elif 18.5 <= imc < 25 (daria para usar assim)
    print(f'Seu IMC é de {imc:.1f} e você esta com o peso ideal.')
elif imc >= 25 and imc < 30:
    print(f'Seu IMC é de {imc:.1f} e você esta com sobrepeso.')
elif imc >= 30 and imc < 40:
    print(f'Seu IMC é de {imc:.1f} e você esta com obesidade.')
else:
    print(f'Seu IMC é de {imc:.1f} e você esta com obesidade mórbida.')
