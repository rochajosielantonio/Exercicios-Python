velocidade = float(input('Qual a velocidade atual do seu carro? KM/h '))
if velocidade > 80:
    print('MULTADO! Você excedeu o limite permitido que é 80 KM/h.')
    #multa = (velocidade - 80) * 7
    print(f'Você deve pagar uma multa de R$ {(velocidade-80)*7:.2f} reais.')
print('Tenha um bom dia! Dirija com segurança!')