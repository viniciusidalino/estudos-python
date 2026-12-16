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
valor_frete = 0
print('=-'*40)

if sigla_estado == 'SP':
    if valor_compra >= 300:
        print('Você ganhou frete grátis!') 
    else:
        valor_frete = 10  
elif sigla_estado == 'RJ' or sigla_estado == 'MG':     
    valor_frete = 20
else:
    valor_frete = 35

print(f'Valor do frete: R${valor_frete:.2f}')
print(f'Total a pagar: R${valor_compra + valor_frete:.2f}')