# = COMENTÁRIO, o python não lê.
# - Variáveis e tipos de dados -

# 1 - O que é uma variável?
# É um espaço reservado na memória, que serve para
# armazenar qualquer tipo de dado.
# 2 - O que é tipagem dinâmica?
# Significa que não é necessário especificar, na
# declaração, o tipo de variável. 

# Exemplo de nome de variável (snake case):
nome_aluno = "Fernando"
nota_aluno = 8

print(nome_aluno)
print(nota_aluno)

# 3 - Quais os tipos de dados em Python?
# int, float (ponto flutuante = Decimais), comples (números complexos),
# str (Strings), bool, list, tuple, sets, dictionary

#Exemplos:
ano_atual = 2026
desconto = 15.59
cidade = "Jandira"
filhos = False
cores = ["branco", "azul", "vermelho"] # -> uma lista é um conjunto de dados.(todos são)
frutas = ("banana", "uva")
# parei no minuto 17:39 da videoaula 3

# notas = {5, 10, 30} -> sets
# Exemplo de dicionário:
clientes = {
    "nome": "maria",
    "altura": 1.95,
    "peso": 60.00
}

# 4 - O que é tipagem forte? # a variável não é alterada automaticamente.
num1 = 23
# num2 = "100"
# print(num1 + num2)

# 5 - Como trocar o tipo de variável?
preco_produto = 1.90 # variável float
preco_produto = str(preco_produto) # trocando o tipo de variável.
preco_produto = float(preco_produto)

print(type (preco_produto)) # type verifica que tipo de variável é.


# ----------

# ENTRADA E SAÍDA DE DADOS EM PYTHON

nome = input("Digite seu nome: ") # tudo o que o input coleta é string.
idade = int(input("Digite sua idade: "))
ano = 2026 - idade

mensagem = f"Olá, seu nome é {nome} e você nasceu no ano de {ano}."

print(mensagem)



