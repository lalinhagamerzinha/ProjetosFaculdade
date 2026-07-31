
# CONCEITO E CARACTERÍSTICAS DAS LISTAS EM PYTHON
# listas são estruturas de dados

# Manipulando listas - list
# Criando uma lista:
nomes = ["Ana", "Pedro"]

print (nomes)
print (f"Lista original: {nomes}")

# Adicionando 3 nomes com for:
for cont in range(1, 4):
    novo_nome = input(f"Digite um nome{cont}: ")
    nomes.append(novo_nome)
print(f"Lista adicionando 3 nomes: {nomes}")

# Adicionando n nomes com while:
resp = "s"
while resp == "s":
    novo_nome = input(f"Digite um nome: ")
    nomes.append(novo_nome)
    resp = input("Deseja cadastrar mais um nome{s/n}")
print(f"Lista adicionando n nomes: {nomes}")

# 18:26

# Listando elementos pela posição/índice.
print (nomes [0])

# Removendo o último elemento da lista
nomes.pop()
print (f"Removendo o último: {nomes}")

# Removendo um elemento qualquer
nomes.remove ("Pedro")
print (f"Removendo um elemento: {nomes}")

# Verificando a existencia de um elemento
nomes_pesquisado = input("Digite um nome para pesquisar: ")
if nomes_pesquisado in nomes:
    print ("Nome cadastrado")
else:
    print ("Nome não cadastrado")
    

# ----------

# TUPLAS EM PYTHON - CONCEITOS E CARACTERÍSTICAS
# Manipulando tuplas - tuple
# tuplas são imutáveis, não se pode alterar elas.
# se tentar manipular ela dá TypeError

cores = ("vermelha", "azul", "amarelo", "verde")
print (f"Meu carro é{cores[2]}")

qtd = len(cores)
print(f"Tenho {qtd} de opções de cores")

cor = input("Digite uma cor")
qtd_cor = cores.count(cor)
print(f"Temos {qtd_cor} tipos de {cor}")



cor = input("Digite uma cor")
if cor in cores:
    qtd_cor = cores.count(cor)
    print(f"Temos {qtd_cor} tipos de {cor}")
else:
    print (f"A cor {cor} não existe na loja")

# Desempacotar elementos em várias variáveis
aluno = ("Leonid", 10, 5)

nome = aluno[0]
nota1 = aluno[1]
nota2 = aluno[2]
#       ou
nome, nota1, nota2 = aluno
media = (nota1 + nota2) / 2

print (f"O aluno {nome} com as notas {nota1} e {nota2} está com a média {media}")






# SEMÂNTICO = LITERAL

