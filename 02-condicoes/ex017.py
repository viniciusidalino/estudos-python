# ========================================
# EX 017 - Frete por estado
# ========================================
# O frete da loja depende do estado:
#   - SP: R$ 10,00
#   - RJ ou MG: R$ 20,00
#   - qualquer outro estado: R$ 35,00
# Promoção: compras a partir de
# R$ 300,00 têm frete grátis, mas
# SÓ para SP.
#
# Leia:
#   - a sigla do estado (o usuário pode
#     digitar em minúsculas e com
#     espaços sobrando)
#   - o valor da compra
#
# Mostre:
#   1. o valor do frete
#   2. o total a pagar
#   Valores com 2 casas decimais.
# ========================================
print('=-'*40)
print('Promoção: compras a partir de')
print('R$ 300,00 têm frete grátis, mas')
print('SÓ para SP.')
print('=-'*40)
sigla_estado = input('Qual a sigla do seu estado ? --> ').strip().upper().replace(' ', '')
valor_compra = float(input('Digite o valor da compra: R$'))
print('=-'*40)

if valor_compra >= 300 and sigla_estado == 'SP':
    print('Você ganhou frete grátis!')
    print('Valor do frete: R$0,00')
    print(f'Total: R${valor_compra:.2f}')
else:
    if valor_compra <= 300 and sigla_estado == 'SP':
        print('Valor do frete: R$10,00')
        print(f'Total: R${valor_compra + 10:.2f}')

if sigla_estado == 'RJ' or sigla_estado == 'MG':
    print('Seu frete ficou: R$20,00')
    print(f'Total: R${valor_compra + 20:.2f}')

if sigla_estado != 'SP' and sigla_estado != 'RJ' and sigla_estado != 'MG':
    print('Seu frete ficou: R$35,00')
    print(f'Total: R${valor_compra + 35:.2f}')
print('=-'*40)