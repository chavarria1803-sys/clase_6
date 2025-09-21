# recorrido de listas: booleanos, cadenas, numeros, decimales guarda en lista y encasillar.
# crear, recorrer y modificar listas
# crear  como listas
# patrones clasicos y algoritomos de orden.

# que es una lista (areglos, arrays)
# es una coleccion de datos, que pueden ser de diferentes tipos.
# se definen con corchetes []

# Es un tipo de datos que agrupa otros tipos de datoscon una lectura secuencial, es decierlos datos van ordenados con un indice. este indice va desde 0,que seria la primera posicion.
# estos se simbolizan ose guardanentre corchetes [] y los tipos de datos que almacenan puede ser todos los primitivos y otros copuestos como trupas,arreglos ydicionarios.
# los datos se separan por comas.
# edades = [15, 18, 12, 21, 36]
# print(edades)
# print(edades [0])
# edades[3] = 19
# print(edades)
# len es una funcion que cuenta los elementos de una lista.
# print(len(edades)).
# recorriendo y acumulando valores numericos.
# edades = [12, 15, 18, 21, 19]
# suma = 0
# for i in range(len(edades)):
#     suma += edades[i]
# print(f"promedio: {suma/len(edades)}")
# recorriendo y acumulando valores de cadenas.

# agregar datos con un input: (sabiendo cuantas posiciones vamos a guardar.)

N = 5
datos = [ ]

for _ in range(N):
    x = int(input("ingrese un numero: "))
    datos.append(x)
    print(datos)
print(f"lista final: {datos}")   
print(datos[-1])# cuenta de forma decendente despues de el ultimo numero ingresado. dependiendo de el dato ingresado nos mostrara el dato ingresado.

