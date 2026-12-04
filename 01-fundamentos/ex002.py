# Ex 002 - Total do pedido
# Leia o nome do produto, o preço unitário
# e a quantidade comprada. Mostre o nome
# do produto e o total a pagar, com 2 casas
# decimais.

nome_produto = str(input('Nome do produto: ')).upper()
valor_unit = float(input('Preço do produto: R$'))
unid_compradas = int(input('Quantidade comprada: '))
total_pagar = valor_unit * unid_compradas

print(f'NOME: {nome_produto} | VALOR UNITÁRIO: R${valor_unit:.2f}')
print(f'Você comprou {unid_compradas} unidade(s) de {nome_produto}. Valor total da compra de R${total_pagar:.2f}')
