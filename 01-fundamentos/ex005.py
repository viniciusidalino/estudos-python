# Ex 005 - Cadastro do cliente
# Leia o nome completo do cliente.
# Mostre:
# - o nome todo em maiúsculas
# - só o primeiro nome
# - quantas letras o nome tem, sem contar os espaços

nome = input('Digite seu nome: ')
nome_separado = nome.split()
remocao_espacos = nome.replace(' ', '')
print(f'MAIUSCULAS: {nome.upper()}')
print(f'Seu primeiro nome é {nome_separado[0]}')
print(f'Seu nome tem {len(remocao_espacos)} letras')