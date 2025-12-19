# aluno = {
#      'nome': 'Paulo',
#      'Idade': 21,
#      'Cidade':'Recife'
# }

# alunos = [
#     {
#         'nome': "Paulo",
#         'idade': 21,
#         'cidade': "Recife"
#     },
#     {
#         'nome': 'Ana',
#         'idade': 19,
#         'cidade': "Olinda"
#     }
# ]

# print(alunos[0]['nome'])
# aluno['Telefone'] = '819000-0000'
# resposta = aluno.get('Estado_civil', "Essa chave não existe!")
# print(resposta)


# lista_numeros = [1,2,3,4,5,6,7,8,9,10]
# tupla_pares = tuple (i for i in lista_numeros if i%2==0)


# Nomes = ["Bruno", "João", "Felipe", "Eike"]
# dicionario_nomes = {i: len(i) for i in Nomes}
# print(dicionario_nomes)

# estoque = {
#     'coca': 10,
#     'fanta': 5,
#     'sprite': 12,
#     'pepsi': 10,
# }
# for chave, valor in estoque.items():
#     print("------------------")
#     print(chave,valor)

aluno = {
    'nome': 'Bruno',
    'idade': 24,
    'curso': 'Engenharia'
}

print(aluno['nome'])

aluno['idade'] = 21


aluno['nota_final'] = 8.5
print(aluno)
#--------------------------------#
produto = {
    'Nome': 'martelo',
    'Preço':25,
    'Categoria':'Ferramenta'
}

print(produto['Preço'])
produto['Preço'] = 15
produto['Em estoque'] = True
print(produto)
#---------------------------------#