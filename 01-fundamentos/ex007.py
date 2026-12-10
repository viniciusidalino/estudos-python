# ========================================
# EX 007 - Etiqueta do pedido
# ========================================
# Leia:
#   - o nome completo do cliente
#   - a cidade de entrega
#
# Mostre:
#   1. o último sobrenome do cliente
#   2. a cidade toda em maiúsculas
#   3. quantas vezes a letra "A" aparece
#      no nome completo, sem importar se
#      foi digitada maiúscula ou minúscula
# ========================================

nome_completo = input('Digite seu nome completo: ').upper()
cidade_entrega = input('Qual a cidade de entrega? -->  ')
partes_nome = nome_completo.split()
total_letras_nome = nome_completo.count('A')

print(f'Seu último nome é: {partes_nome[-1]}')
print(f'A cidade de entrega será: {cidade_entrega.upper()}')
print(f'Seu nome repetiu a letra A {total_letras_nome} vezes')