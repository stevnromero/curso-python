# SUMAS
def suma(numero1, numero2):
    return numero1 + numero2
print(suma(int(input("ingresa un numero: ")),
                     int(input("ingresa otro numero: "))))



"""
# RESTAS
lista_numeros = [int(input("ingresa un numero: ")), 
                 int(input("ingresa segundo numero: "))]
operacion = lista_numeros[0] - lista_numeros[1] 
print(operacion)


# MULTIPLICACION
def multiplicacion(numero1):
    return lambda x: int(x) * int(numero1)
dividir = multiplicacion(int(input("ingresa un numero: ")))
print(dividir(int(input("ingresa otro numero: "))))


# DIVISIONES

def division(numero1):
    return lambda x: int(x) / int(numero1)
dividir = division(int(input("ingresa un numero: ")))
print(dividir(int(input("ingresa otro numero: "))))


# MODULO

def modulo(numero1):
    Definicion = numero1 % 2
    if Definicion == 0:
        print("Es par")
    else:
        print("Es impar")
    modulo(int(input("ingresa un numero: ")))
resultado = suma + modulo
print(resultado)"""


# Resultado de las operaciones dadas

"""try:
    def suma(numero1, numero2):
        return numero1 + numero2

    def resta(numero1, numero2):
        return numero1 - numero2

    def multiplicacion(numero1, numero2):
        return numero1 * numero2

    def division(numero1, numero2):
        return numero1 / numero2

    def modulo(numero1):
        numero1 % 2
       
    resultado_1 = suma(int(input("ingresa un numero de la suma: ")),20)
    resultado_2 = resta(int(input("ingresa un numero de la resta: ")),10)
    resultado_3 = multiplicacion(int(input("ingresa un numero de la multipliacion: ")),4)
    resultado_4 = division(float(input("ingresa un numero de la division: ")),2)
    resultado_5 = modulo(int(input("ingrese un numero de modulo: ")))
    subtotal = resultado_1 + resultado_2 + resultado_3 + resultado_4 + resultado_5
    print(f"la suma total de la factura es: {subtotal}") 
    Iva = subtotal * 19/100
    print(f"el valor del Iva es: {Iva}")
    retefuente = subtotal * 35/100
    print(f"el valor del retefuente es: {retefuente}")
    total = subtotal + Iva - retefuente
    print(f"el valor total es: {total}")

except:
    ValueError
    print(ValueError("no se puede hacer la operacion!"))

finally:     
    print(str(input("Dame un feedback: ")))
"""
    
# suma tres numeros

"""def suma(numero1, numero2):
    return numero1 + numero2 + 35
print(suma(int(input("ingresa un numero: ")),
                     int(input("ingresa otro numero: "))))"""


# combinacion de operaciones
"""def operate(num1, num2, num3, num4, num5, num6):
    return num1 + num2 - num3 * num4 / num5 % num6
print(operate(300, 234, 32, 2, 2, 10))"""