# ========================================
# EX 009 - E-mail do cliente
# ========================================
# Leia:
#   - o e-mail do cliente (ele pode
#     digitar com espaços sobrando e com
#     letras maiúsculas misturadas)
#
# Mostre:
#   1. o e-mail limpo: sem os espaços
#      sobrando e todo em minúsculas
#   2. se o e-mail tem o "@"
#   3. quantos caracteres o e-mail
#      limpo tem
# ========================================

email = input('Digite seu melhor e-mail: ').strip().lower()
email_limpo = email.replace(' ', '')
print(email_limpo)
if '@' in email_limpo:
    print('Seu e-mail tem @')
else:
    print('Seu e-mail não tem @, sugiro que verifique se está correto.')
print(f'O email limpo tem {len(email_limpo)} caracteres')
