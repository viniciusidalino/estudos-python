# ========================================
# EX 008 - Descrição do produto
# ========================================
# Leia:
#   - a descrição de um produto
#     (o usuário pode digitar espaços
#     sobrando no começo e no fim)
#
# Mostre:
#   1. a descrição sem os espaços
#      sobrando no começo e no fim
#   2. quantas palavras a descrição tem
#   3. se a descrição tem a palavra "ROSA",
#      sem importar maiúscula ou minúscula
# ========================================

descricao_produto = input('Digite a descrição do produto: ').strip()
contagem_palavras = descricao_produto.split()
padronizacao_descricao = descricao_produto.upper()

print('=-'*40)
print(f'DESCRIÇÃO DO PRODUTO: {descricao_produto}')
print(f'A descrição tem {len(contagem_palavras)} palavras')
if 'ROSA' in padronizacao_descricao:
    print('A descrição possui a palavra ROSA')
else:
    print('A descrição NÃO possui a palavra ROSA')
print('=-'*40)
