# ========================================
# EX 013 - Conferência de etiqueta
# ========================================
# As etiquetas de produto da loja seguem
# sempre este formato, com 7 caracteres:
#   LB-0123
#   (LB + traço + número com 4 dígitos)
#
# Leia:
#   - o código da etiqueta (o usuário
#     pode digitar em minúsculas e com
#     espaços sobrando nas pontas)
#
# Mostre:
#   1. o código limpo e em maiúsculas
#   2. o número da etiqueta (os 4
#      dígitos finais)
#   3. se o código tem exatamente 7
#      caracteres ou não
#   4. se o código começa com "LB"
#      ou não
# ========================================

print('=-'*30)
print('EXEMPLO: LB-0938')
codigo_etiqueta = input('Digite o código da etiqueta: ').strip().upper()
print('=-'*30)

print(f'O código é: {codigo_etiqueta}')
print(f'O número da etiqueta é: {codigo_etiqueta[3:]}')

if len(codigo_etiqueta) == 7:
    print('O código tem 7 caracteres')
else:
    print('O código NÃO tem 7 caracteres e está errado, verifique.')

if codigo_etiqueta.startswith('LB'):
    print('O código começa com LB')
else:
    print('O código NÃO começa com LB')

