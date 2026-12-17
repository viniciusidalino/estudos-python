# ========================================
# EX 021 - Brinde do pedido
# ========================================
# A loja dá brindes conforme o valor do
# pedido, mas só para cliente cadastrado:
#   - pedido de R$ 200,00 ou mais:
#     brinde grande
#   - pedido de R$ 100,00 até menos de
#     R$ 200,00: brinde pequeno
#   - pedido abaixo de R$ 100,00: sem
#     brinde
# Cliente não cadastrado não ganha brinde,
# qualquer que seja o valor.
#
# Leia:
#   - o valor do pedido
#   - se o cliente é cadastrado (S ou N)
#
# Mostre:
#   1. qual brinde o cliente ganhou, ou
#      que não ganhou brinde
#   2. se o cliente não é cadastrado e o
#      pedido é de R$ 100,00 ou mais,
#      avise que, se fosse cadastrado,
#      ganharia brinde
# ========================================

print('=-'*40)
print('OBS: Não utilize vírgulas, apenas ponto.')
valor_pedido = float(input('Valor do pedido: R$'))
print('=-'*40)
print('Digite apenas [S/N]')
cadastrado = input('Você é cadastrado na loja? --> ').strip().upper()

print('=-'*40)
print(f'VALOR DO PEDIDO: R${valor_pedido:.2f}')
if cadastrado == 'S':
    if valor_pedido >= 200:
        brinde = 'GRANDE'
        print(f'Você ganhou o brinde: {brinde}')
    elif valor_pedido >= 100:
        brinde = 'PEQUENO'
        print(f'Você ganhou o brinde: {brinde}')
    else:
        print('Pedido sem brinde')
else:
    if cadastrado == 'N':
        print('Pedido sem brinde.')
    if valor_pedido >= 100:
        print('Se você fosse cadastrado, ganharia brinde.')
print('=-'*40)  