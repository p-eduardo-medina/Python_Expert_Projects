def division(a, b):
    entero, residuo = divmod(a,b)
    if residuo == 0: return str(entero)+'.0'
    posiciones,digitos ={}, []
    while residuo!=0 and residuo not in posiciones:
        posiciones[residuo] = len(digitos)
        intNuevo, residuo = divmod(residuo*10, b)
        digitos.append(str(intNuevo))
    if residuo == 0: return str(entero)+'.'+''.join(digitos) 
    inicio_periodo = posiciones[residuo]
    parte_no_periodica = "".join(digitos[:inicio_periodo])
    periodo = "".join(digitos[inicio_periodo:])
    return f"{entero}.{parte_no_periodica}({periodo})"


print(f'Calculate solution ➞ {division(1, 7)} || Expected Solution ➞ "0.(142857)"')
print(f'Calculate solution ➞ {division(1, 77)} || Expected Solution ➞ "0.(012987)"')
print(f'Calculate solution ➞ {division(2, 5)} || Expected Solution ➞ "0.4"')
print(f'Calculate solution ➞ {division(1, 6)} || Expected Solution ➞ "0.1(6)"')
print(f'Calculate solution ➞ {division(1, 3)} || Expected Solution ➞ "0.(3)"')
