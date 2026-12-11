# ========================================
# EX 014 - Frete da loja
# ========================================
# A loja dá frete grátis para compras a
# partir de R$ 150,00. Abaixo disso, o
# frete custa R$ 15,00.
#
# Leia:
#   - o valor da compra
#
# Mostre:
#   1. se a compra ganhou frete grátis
#      ou não
#   2. o valor do frete
#   3. o total a pagar (compra + frete)
#   Valores com 2 casas decimais.
# ========================================

print('=-'*40)
print('EXEMPLO: R$1249.90 (Utilize ponto ao invés de vírgula)')
valor_compra = float(input('Digite o valor da compra: R$'))

print('=-'*40)
if valor_compra >= 150:
    valor_frete = 0
    print('Sua compra atingiu o valor de R$150,00 e ganhou frete grátis!')
else:
    valor_frete = 15
    print('Sua compra está abaixo de R$150,00 e você vai ter que pagar o frete.')

valor_total = valor_compra + valor_frete
print(f'Valor do frete: R${valor_frete:.2f}')
print(f'Total a pagar: R${valor_total:.2f}')
print('=-'*40)

