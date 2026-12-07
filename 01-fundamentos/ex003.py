# Ex 003 - Promoção da loja
# Leia o nome de um produto e o preço dele.
# A loja está dando 12% de desconto.
# Mostre o preço original, o valor do
# desconto e o preço final, todos com
# 2 casas decimais.

porcentagem_desconto = 12

print('*-'*20)
cabecalho_1 = f"ATENÇÃO!!! BLACK FRIDAY MALUCA"
cabecalho_2 = f"Toda a loja com {porcentagem_desconto}% de desconto"
print(f'{cabecalho_1:^40}')
print(f'{cabecalho_2:^40}')
print('*-'*20)

nome_produto = str(input('Nome do produto: ')).upper()
preco_original = float(input('Preço do produto: '))

valor_desconto = preco_original * (porcentagem_desconto / 100)
preco_desconto = preco_original - valor_desconto

print('*-'*40)
print(f'Você está comprando {nome_produto}, o preço original do produto é de R${preco_original:.2f},')
print(f'mas você ganhou {porcentagem_desconto}% de desconto e vai pagar apenas R${preco_desconto:.2f}')
print(f'Você ganhou R${valor_desconto:.2f} de desconto nesse produto!')
print('*-'*40)