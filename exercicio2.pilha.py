historico_acoes = []
historico_acoes.append('Escreveu título')
historico_acoes.append('Inseriu imagem')
historico_acoes.append('Mudou cor da fonte')
historico_acoes.append('Apagou parágrafo')

print(f'Ação desfeita: {historico_acoes.pop()}')
print(f'Ação desfeita: {historico_acoes.pop()}')
print(f'Ação no topo: {historico_acoes[-1]}')
