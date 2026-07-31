# ESTRUTURA CONDICIONAL/DESVIO PADRÃO/ESTRUTURA DE DECISÃO/CONTROLE OU DESVIO DE FLUXO

"""
SEM ESTRUTURA CONDICIONAL:
OVAL = início
TECLADO = H, V
RETÂNGULO = S <- H * V
AQUELE SÍMBOLO = S
OVAL = fim

COM ESTRUTURA CONDICIONAL: # normalmente são True ou False
          Início
           H,V
        and, or, not (quando houver mais alguma condição)
LOSANGULO = desvio condicional
          H >=100
False    <-      ->      True
B <- 0                 B <- 500
   |_________o_____________| aqui o é "SE", estrutura condicional
             |
     S <- H * V + B
             S
            fim


"""

horas_trabalhadas = float(input("Digite a quantidade de horas: "))
valor_hora = float(input("Digite o valor/hora: "))

if (horas_trabalhadas >= 100):
    bonus = 500.00
else:
    bonus = 0

salario = horas_trabalhadas * valor_hora + bonus

print (f"Seu salário é de {salario}")

# ----------

# ESTRUTURAS CONDICIONAIS COMPLEXAS (aninhado = + de duas respostas)

anos_experiencia = int(input("Digite os anos de experiência: "))

if anos_experiencia == 0:
    nivel = "estagiário"
elif anos_experiencia <= 3:
    nivel = "júnior"
elif anos_experiencia <= 8:
    nivel = "pleno"
else:
    nivel = "sênior"

print(f"Você é um desenvolvedor do nível: {nivel}")


nota = float(input("Digite sua nota: "))
frequencia = int(input("Digite sua frequência: "))

if nota >= 5 and frequencia >= 75: # and trabalho_realizado == "S":
    situacao = "aprovado"
elif nota >= 5 or frequencia >= 75:
    situacao = "recuperação" 
else:
    situacao = "reprovado"

print(f"Você está {situacao}!")


