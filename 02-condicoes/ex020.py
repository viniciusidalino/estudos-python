# ========================================
# EX 020 - Tamanho da roupinha
# ========================================
# A loja vende roupas de bebê nestes
# tamanhos, conforme a idade:
#   - até 1 mês: RN
#   - de 2 a 3 meses: P
#   - de 4 a 6 meses: M
#   - de 7 a 9 meses: G
#   - acima de 9 meses: a loja não tem
#     o tamanho
#
# Leia:
#   - a idade do bebê em meses
#   - se é para presente (S ou N)
#
# Mostre:
#   1. o tamanho indicado, ou que a loja
#      não tem o tamanho
#   2. se for para presente, avise que
#      a embalagem de presente custa
#      R$ 5,00 a mais (só se a loja
#      tiver o tamanho)
# ========================================

print('=-'*40)
print('Digite apenas o número!')
idade = int(input('Quantos meses o bebê tem? --> '))
preco_embalagem = 5
print('=-'*40)
if idade > 9:
    print('A loja não possui tamanhos acima de 9 meses')
else:
    print('Digite apenas [S/N]')
    presente = input('É para presente? --> ').strip().upper()
    if idade <= 1:
        tamanho_indicado = 'RN'
    elif idade <= 3:
        tamanho_indicado = 'P'
    elif idade <= 6:
        tamanho_indicado = 'M'
    elif idade <= 9:
        tamanho_indicado = 'G'
    print('=-'*40)
    print(f'TAMANHO INDICADO: {tamanho_indicado}')
    if presente == 'S':
        print(f'A embalagem para presente custará R${preco_embalagem:.2f} a mais')
print('=-'*40)