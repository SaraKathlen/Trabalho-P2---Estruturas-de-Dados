notas = [7.5, 8.0, 5.5, 9.0, 6.0]
media = sum(notas) / len(notas)
aprovados = sum(nota >= 7.0 for nota in notas)

print(f'Média geral: {media:.2f}')
print(f'Maior nota: {max(notas)}')
print(f'Menor nota: {min(notas)}')
print(f'Alunos aprovados: {aprovados}')
