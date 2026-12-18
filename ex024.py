#Criar um programa que tem ou não Santo como primeira palavra
city = str(input('Qual o nome da sua cidade? ')).strip()
print(city[:5].upper() == 'SANTO')
