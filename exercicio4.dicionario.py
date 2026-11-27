agenda = {
    'Ana': '9999-1111',
    'Bruno': '9888-2222',
    'Carla': '9777-3333',
    'Diego': '9666-4444'
}

agenda['Elisa'] = '9555-5555'
agenda['Ana'] = '9444-6666'

nome = 'Ana'
if nome in agenda:
    print(f'Telefone de {nome}: {agenda[nome]}')
else:
    print('Contato não encontrado')

del agenda['Bruno']

print('Contatos restantes:')
for contato, telefone in agenda.items():
    print(f'{contato}: {telefone}')

