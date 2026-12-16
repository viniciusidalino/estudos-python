# ========================================
# EX 019 - Pedido de troca
# ========================================
# A loja aceita troca de produto só se:
#   - a compra foi feita há até 7 dias
#   - E o produto ainda está com a
#     etiqueta
#
# Leia:
#   - há quantos dias foi a compra
#   - se o produto está com etiqueta
#     (o cliente responde S ou N, em
#     maiúscula ou minúscula)
#
# Mostre:
#   1. se a troca foi aprovada ou negada
#   2. se negada, o motivo: prazo
#      vencido, sem etiqueta, ou os dois
# ========================================

print('=-'*40)
print('Digite apenas o número!')
dias_compra = int(input('Há quantos dias foi feita essa compra? --> '))
print('=-'*40)
print('Digite apenas [S/N]')
etiqueta = input('O produto está com etiqueta? --> ').strip().upper()

if dias_compra <= 7 and etiqueta == 'S':
    print('TROCA APROVADA')
else:
    print('TROCA REPROVADA')
    if dias_compra > 7 and etiqueta == 'N':
        print('MOTIVO: PRAZO VENCIDO E SEM ETIQUETA')
    elif dias_compra > 7:
        print('MOTIVO: PRAZO VENCIDO')
    else:
        print('MOTIVO: SEM ETIQUETA')

