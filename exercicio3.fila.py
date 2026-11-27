from collections import deque

fila_clientes = deque()
fila_clientes.append('Lucas')
fila_clientes.append('Mariana')
fila_clientes.append('Pedro')
fila_clientes.append('Sofia')

print(f'Cliente atendido: {fila_clientes.popleft()}')
print(f'Cliente atendido: {fila_clientes.popleft()}')
fila_clientes.append('Rafael')

print('Clientes aguardando:', ', '.join(fila_clientes))
print(f'Pessoas na fila: {len(fila_clientes)}')
