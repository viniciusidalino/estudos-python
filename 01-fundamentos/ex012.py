# ========================================
# EX 012 - Telefone do cliente
# ========================================
# Os telefones chegam do cadastro sempre
# neste formato, com 15 caracteres:
#   (11) 98765-4321
#
# Leia:
#   - o telefone do cliente
#
# Mostre, separadamente:
#   1. o DDD (só os 2 números, sem os
#      parênteses)
#   2. o número completo, sem o DDD
#   3. se o número começa com 9
# ========================================

print('EXEMPLO: (00) 00000-0000')
numero = input('Digite seu número com DDD: ')
numero_sem_ddd = numero[4:15].strip()
print('=-'*40)
print(f'DDD do cliente: {numero[1:3]}')
print(f'Número do cliente: {numero_sem_ddd}')
if numero_sem_ddd.startswith('9'):
    print('O número começa com 9.')
else:
    print('O número NÃO começa com 9.')
print('=-'*40)

