#importando biblioteca
import random # Números aleatórios
import subprocess # Processos


def soma (a, b):
    return a + b

def subtracao (a, b):
    return a - b

def multiplicacao (a, b):
    return a * b

def divisao (a, b):
    return  a / b


primeiro_num = float(input('Informe o primeiro número: '))
segundo_num = float(input('Informe o segundo número: '))

print(""""
[2] - Soma
[3] - Subtração
[4] - Multiplicação
[5] - Divisão
""")

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = soma(primeiro_num, segundo_num)
        
    case 3:
        resultado = subtracao(primeiro_num, segundo_num)
        
    case 4:
        resultado = multiplicacao(primeiro_num, segundo_num)

    case 5:
            if segundo_num != 0:
                resultado = divisao(primeiro_num, segundo_num)
            
            else:
                resultado = 'Não pode dividir por zero'
            
    case _:
        resultado = 'Opção inválida'
        #print('Opção inválida')

print(f'Resultado: {resultado}')