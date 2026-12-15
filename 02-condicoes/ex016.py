# ========================================
# EX 016 - Forma de pagamento
# ========================================
# A loja aceita três formas de
# pagamento:
#   [1] PIX: 10% de desconto
#   [2] Cartão à vista: preço normal
#   [3] Cartão em 3x: 5% de acréscimo
#
# Leia:
#   - o valor da compra
#   - a forma de pagamento (1, 2 ou 3)
#
# Mostre:
#   1. a forma de pagamento escolhida
#   2. o total a pagar
#   3. só na opção 3: o valor de cada
#      parcela
#   Se o cliente digitar uma opção que
#   não existe, avise que a opção é
#   inválida.
#   Valores com 2 casas decimais.
# ========================================

print('-='*30)
print('A loja aceita três formas de pagamento!')
print('[1] PIX: 10% de desconto')
print('[2] Cartão à vista: preço normal')
print('[3] Cartão em 3x: 5% de acréscimo')
print('-='*30)
valor_compra = float(input('Digite o valor da compra: R$'))
forma_pagto = int(input('Qual sua forma de pagamento? --> '))
tot_parcelas = 3
print('-='*30)

if forma_pagto == 1:
    print('FORMA DE PAGAMENTO: [1] PIX')
    valor_com_desconto = valor_compra - valor_compra * (10 / 100)
    print(f'Sua compra ficou R${valor_com_desconto:.2f} com 10% de desconto no PIX')
elif forma_pagto == 2:
    print('FORMA DE PAGAMENTO: [2] CARTÃO À VISTA')
    print(f'Valor da compra: R${valor_compra:.2f} (SEM DESCONTO)')
elif forma_pagto == 3:
    print('FORMA DE PAGAMENTO: [3] CARTÃO EM 3x')
    valor_com_acrescimo = valor_compra + valor_compra * (5 / 100)
    print(f'Valor total com acréscimo de 5%: R${valor_com_acrescimo:.2f}')
    print(f'Valor da parcela: R${valor_com_acrescimo / tot_parcelas:.2f}')
else:
    print('Forma de pagamento selecionada inválida, verifique.')
print('-='*30)
    