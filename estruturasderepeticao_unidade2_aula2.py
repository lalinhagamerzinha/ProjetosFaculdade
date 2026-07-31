
# O QUE SÃO ESTRUTURAS DE REPETIÇÃO?

numero = int(input("Digite um número: "))

print(f"Tabuada do {numero}: ")

resultado = 1 * numero
print(f"{numero} X 1 = {resultado}")

"""
resultado = 2 * numero
print(f"{numero} X 2 = {resultado}")

resultado = 3 * numero
print(f"{numero} X 3 = {resultado}")



"""

for i in range(1, 11):
    resultado = numero * i
    print(f"numero X {i} = {resultado}")





# WHILE NÃO TEM LIMITE - laço
senha = input ("Digite sua senha: ")
senha_correta = "123"

while senha != senha_correta:
    print ("Senha incorreta! Tente novamente")
    senha = input ("Digite sua senha: ")

print ("Acesso permitido!")


