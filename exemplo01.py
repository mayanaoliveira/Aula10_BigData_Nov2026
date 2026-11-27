def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b
    return b, s

# Inicio do código
META = 12000

venda = float(input('Informe a venda do vendedor: '))
salario = float(input('Informe salário: '))

if venda >= META: 
    # Chama a função para o bonus de 10%
    calcula_bonus( venda, salario)

else:
    print('Sem Bônus')
    print(f'Salário: R$ {salario}')