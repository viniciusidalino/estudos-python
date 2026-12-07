# Ex 004 - Parcelamento
# Leia o valor total de uma compra e em
# quantas parcelas o cliente quer pagar.
# Mostre o valor de cada parcela com
# 2 casas decimais.

valor_total = float(input('Valor total da compra: R$'))
print('=-'*40)
print('Quer parcelar em quantas vezes?')
num_parcelas = int(input('Parcelas: '))
print('=-'*40)
valor_parcela = valor_total / num_parcelas
print(f'O valor total da compra é de R${valor_total:.2f}')
print(f'Você parcelou a compra em {num_parcelas} vezes.')
print(f'E vai pagar R${valor_parcela:.2f} por mês.')
print('=-'*40)