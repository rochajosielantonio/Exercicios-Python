nota1 = float(input('Qual a primeira nota do aluno? '))
nota2 = float(input('Qual a segunda nota do aluno? '))
media = (nota1 + nota2) / 2
if media < 5:
    print(f'Sua média foi de {media:.1f} e você foi REPROVADO.')
elif media >= 5 and media <= 6.9:
    print(f'Sua média foi de {media:.1f} e você esta de RECUPERACÃO.')
elif media >= 7:
    print(f'Sua média foi de {media:.1f} parabéns você foi APROVADO!')
