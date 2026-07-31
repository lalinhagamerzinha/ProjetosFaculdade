
# CARACTERÍSTICAS E DEFINIÇÃO DE CONJUNTOS (sets) EM PYTHON
# não tem índice e não posso repetir elementos aqui

usuarios = {"ana", "maria"}
usuarios.add("Felipe")
print(usuarios)

usuario_digitado = input("Digite seu usuário: ")
if usuario_digitado in usuarios:
    print(f"Usuário cadastrado!")
else:
    print(f"Usuário não cadastrado!")

novos_usuarios = {"Felipe", "Pedro", "Marcos"}

print(usuarios)
print(novos_usuarios)

todos_usuarios = usuarios.union(novos_usuarios)
print(f"união: {todos_usuarios}")

usuarios_comuns = usuarios.intersection(novos_usuarios)
print(f"interseção: {usuarios_comuns}")

usuarios_diferentes = usuarios.difference(novos_usuarios)
print(f"diferença: {usuarios_diferentes}")
# operações com conjuntos


# ----------


# DICIONÁRIOS EM PYTHON


# Manipulando dicionários
# seus índices não precisam ser necessariamente números.

# cliente = {"nome": "Laiza", "cidade": "São Roque"}
#              |           |
#           CHAVE       VALOR = estrutura de um dicionário

cliente = {
    "nome": "Laiza",
    "cidade": "São Roque",
    "ano_nasc": 1976,
    "ativo": False
}

print(cliente["nome"])

# como atualizar um dado:
cliente["ano_nasc"] = 2000
print(cliente)

# deletando um dado:
del cliente["cidade"]
print(cliente)

# verificar existência de um dado:
if "ano_nasc" in cliente:
    print(f"O cliente nasceu em: {cliente['ano_nasc']}")
else:
    print(f"Não existe a chave ano_nasc")

print("Lista de Valores.")
for valor in cliente.values():
    print(valor)

print("Lista de Chaves.")
for chave in cliente.keys():
    print(chave)

#