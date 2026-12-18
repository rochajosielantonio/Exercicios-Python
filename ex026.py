frase = str(input('Digite uma frase: ')).strip().upper()
print(f'A letra A aparece {frase.count("A")} vezes.')
print(f'A letra A aprece na posição {frase.find('A')+1}')
print(f 'A última vez que aparece a letra A é na posição {frase.rfind('A')+1}')