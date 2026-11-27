def dobro (x):
    res = x * 2
    return res

def triplo (x):
    res = x * 3
    return res

def quadrado (x):
    res = x **2
    return res

valor = float(input('Informe um valor: '))

print(""""
[2] - Dobro
[3] - Triplo
[4] - Quadrado
""")


opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(valor)
        # print(f'O dobro é {dobro_num}')

    case 3:
        resultado = triplo(valor)
        # print(f'O triplo é {triplo_num}')

    case 4:
        resultado = quadrado(valor)
        # print(f'O  quadrado é {quadrado_num}')

    case _:
        resultado = 'Opção inválida'
        #print('Opção inválida')

print(f'Resultado: {resultado}')

        


