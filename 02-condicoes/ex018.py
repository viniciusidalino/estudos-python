# ========================================
# EX 018 - Categoria do cliente
# ========================================
# A loja classifica os clientes pelo
# total comprado no mês:
#   - abaixo de R$ 500,00: BRONZE,
#     sem cupom
#   - de R$ 500,00 até R$ 999,99: PRATA,
#     cupom de 5%
#   - a partir de R$ 1.000,00: OURO,
#     cupom de 10%
#
# Leia:
#   - o nome do cliente
#   - o total comprado no mês
#
# Mostre:
#   1. o nome do cliente e a categoria
#   2. a porcentagem do cupom
# ========================================

print('=-'*40)
nome_cliente = input('Digite seu nome: ').strip().upper()
total_compras = float(input('Total comprado no mês: R$'))
porcentagem_cupom = 0
print('=-'*40)

print(f'NOME DO CLIENTE: {nome_cliente}')
if total_compras < 0:
    print('Valor de compra inválido, verifique.')
else:
    if total_compras < 500:
        print('CATEGORIA: BRONZE')
        print('SEM DIREITO A CUPOM')
    elif total_compras < 1000:
        porcentagem_cupom = 5
        print('CATEGORIA: PRATA')
    else:
        porcentagem_cupom = 10
        print('CATEGORIA: OURO')
print(f'VOCÊ TEM DIREITO A {porcentagem_cupom}% DE DESCONTO')