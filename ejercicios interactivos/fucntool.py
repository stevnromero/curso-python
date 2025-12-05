"""import functools
import operator

def frase(name):
    adding = functools.partial(str.format, "mi nombre es {}")
    return adding(name)
print(frase("paola"))

def suma(num):
    sum = functools.partial(operator.add, num)
    return(sum(5))
print(suma(3))

num = "3"
print(num.isnumeric())


def sum_list():
    lista = [1, 2, 3, 4, 5]
    lista.append(6)
    suma = "la suma total es de: {} ".format(sum(lista))
    maximo = "el numero maximo es: {} y el minimo es: {}".format(max(lista), min(lista))
    print(maximo)
    return suma
print(sum_list())


lista = [13, 41, 7, 2, 5]
index = lista[1]
print(index)

if 13 in lista:
    print("Yes, el numero esta aqui")
else:
    print("NOU")"""

"""lista_numeros = [5,10,24,51,17,27]
lista_ropa = ["sweaters", "Zapatos", "jeans", "Camisetas","sweaters"]
lista_ropa.extend(lista_numeros)
x = lista_ropa.index("Zapatos")
y = lista_numeros.index(10)
print(lista_ropa)
print(f"{x} tiene la talla de calzado numero {y}")

for x in lista_numeros:
    multiply = x * 2
    print(multiply)"""
    
    
# simple
"""lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
product = int(input("ingresa el producto: "))
multiplicador = str(input("ingresa el multiplicador: "))

for x in lista_numeros:
    print(x, "X" , multiplicador , "=", x * product)"""
    
# avanzada
"""for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()  # Línea en blanco entre tablas"""
