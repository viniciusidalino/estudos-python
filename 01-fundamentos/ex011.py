# ========================================
# EX 011 - Data da entrega
# ========================================
# As datas de entrega chegam do sistema
# sempre neste formato, com 10
# caracteres:
#   15/12/2026
#
# Leia:
#   - a data de entrega
#
# Mostre, separadamente:
#   1. o dia
#   2. o mês
#   3. o ano
# ========================================

data_entrega = input('Digite a data de entrega: [XX/XX/XXXX] --> ')
print(f'Sua entrega está prevista para o dia {data_entrega[0:2]} do {data_entrega[3:5]} de {data_entrega[6:10]}')
