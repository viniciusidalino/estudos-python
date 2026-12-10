# ========================================
# EX 010 - Código do pedido
# ========================================
# Os códigos de pedido da loja sempre
# têm 11 caracteres neste formato:
#   PED20260451
#   (PED + ano com 4 dígitos + número
#   do pedido com 4 dígitos)
#
# Leia:
#   - o código de um pedido
#
# Mostre, separadamente:
#   1. o prefixo (as 3 primeiras letras)
#   2. o ano do pedido
#   3. o número do pedido (os 4 últimos)
# ========================================

codigo_pedido = input('Digite o código do pedido: ')
print(f'Prefixo: {codigo_pedido[0:3]}')
print(f'Ano do pedido: {codigo_pedido[3:7]}')
print(f'Código do pedido: {codigo_pedido[7:11]}')