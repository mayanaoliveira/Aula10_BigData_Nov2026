def calcular_multa(peso):
    if peso > 100:
        excesso = peso - 100
        multa = excesso * 4
        return multa
    else:
        return 0


peso = float(input("Informe o peso dos peixes: "))

multa = calcular_multa(peso)

if multa > 0:
    print(f"Valor da multa: R$ {multa:.2f}")
else:
    print("Não houve excesso. Sem multa!")



    