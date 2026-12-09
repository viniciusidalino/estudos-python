# Ex 006 - Busca no catálogo
# Leia o nome de um produto.
# Mostre:
# - se o nome começa com "KIT"
# - se o nome tem a palavra "BABY" em qualquer lugar
# - em que posição aparece a primeira letra "A"
# Considere que o usuário pode digitar em minúsculas ou maiúsculas.

nome_produto = input('Digite o nome do produto: ').upper()
primeira_letra_a = nome_produto.find('A')

print(f'Nome do produto: {nome_produto}')

if nome_produto.startswith('KIT'):
    print(f'O nome {nome_produto} começa com a palavra KIT.')
else:
    print(f'O nome {nome_produto} NÃO começa com a palavra KIT.')

if 'BABY' in nome_produto:
    print('O nome tem a palavra BABY')
else:
    print('O nome NÃO tem a palavra BABY')

if 'A' in nome_produto:
    print (f'A primeira letra A aparece na posição {primeira_letra_a + 1}')
else:
    print('O produto não tem letra A')        