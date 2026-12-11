# ========================================
# EX 015 - Desconto no atacado
# ========================================
# A loja dá desconto conforme a
# quantidade de peças compradas:
#   - de 1 a 9 peças: sem desconto
#   - de 10 a 49 peças: 5% de desconto
#   - 50 peças ou mais: 10% de desconto
#
# Leia:
#   - a quantidade de peças
#   - o preço de cada peça
#
# Mostre:
#   1. a porcentagem de desconto
#      aplicada
#   2. o valor sem desconto
#   3. o valor do desconto
#   4. o total a pagar
#   Valores com 2 casas decimais.
# ========================================

print('=-'*40)
qtd_pecas = int(input('Quantidade de peças compradas: '))
preco_unit = float(input('Digite o preço das peças escolhidas: R$'))
desconto = 0
valor_sem_desconto = qtd_pecas * preco_unit

print('=-'*40)
if qtd_pecas <= 9:
    print('Menos de 10 peças, você não ganhou desconto!')
elif qtd_pecas <= 49:
    desconto = 5
    print(f'Você comprou entre 10 e 49 peças, ganhou {desconto}% de desconto')
else:
    desconto = 10
    print(f'Você comprou 50 ou mais peças, ganhou {desconto}% de desconto')

valor_desconto = valor_sem_desconto * (desconto / 100)
print(f'Valor sem desconto: R${valor_sem_desconto:.2f}')
print(f'Valor do desconto: R${valor_desconto:.2f}')
print(f'Total a pagar: R${valor_sem_desconto - valor_desconto:.2f}')
print('=-'*40)