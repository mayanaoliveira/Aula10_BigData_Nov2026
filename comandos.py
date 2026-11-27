def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    return a / b

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = int(input("Escolha uma opção: "))

match opcao:
    case 1:
        print(soma(n1, n2))
    case 2:
        print(subtracao(n1, n2))
    case 3:
        print(multiplicacao(n1, n2))
    case 4:
        if n2 != 0:
            print(divisao(n1, n2))
        else:
            print("Não pode dividir por zero")
    case _:
        print("Opção inválida")








#Básicos

# print() - Exibe a informação na tela
# input() - Solicita uma informação ao usuário
# int() - Converte número inteiro
# float () - Converte para o número decimal
# srt( ) - Converte para texto
# Insere comentário
# \n Pula uma linha
#:. Exibe um número com duas casas decimais 
#[] Criar uma lista
# {} # Criar um dicionário neste exemplo
# range (3) repete x
# append() Adiciona um elemento a lista
# for livro in livros Percorre cada livro cadastrado
# livro["ano"] Acessar o ano de publicação
# >= 2020 filtra os livros publicados de 2020 em diante 
#CTRL + K / CTRL + C - Comenta de uma única vez 
# def Cria uma função.
# if Verifica uma condição.
# else Executa caso a condição seja falsa.
# return Retorna o resultado da função.
# float Permite números decimais.
# input Recebe a informação digitada.
# print Exibe o resultado.
# :.2f Formata com duas casas decimais.







