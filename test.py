

# fito = 'perro'

# if (fito == 'perro'):
#     print('Le doy comida')
# elif (fito == 'gato'):
#     print('Le doy poca comida')
# else:
#     print('No le doy comida')


#tipo de datos 
#str => String => cadena de texto
#Int => enteros
#float => decimales
#bool => True o false

nombre = "Anggy"
edad = 34
altura = 1.70
esMayorDeEdad = true

#Entrada y salida de datos para sacar datos es print y para entrar datos es input

print(nombre)
input("cual es tu fruta favorita : ")

#Convertir Tipos de Datos
añodenacimiento = int(input("ingresa tu año de nacimiento:"))

#con la funcion type veo el tipo de dato y verifico que de str haya pasado a int
print(type(añodenacimiento))

#operacions artitmeticas
resultado = 3+5
print(resultado)

potencia = 2**2
print(potencia)

division = 10 / 5
print/division)

divisionentero = 10 // 5
print/divisionentero)

resto = 4 % 2
print(resto)

#operaciones relacionales ><
result = 5 > 2 #aqui seria 5 es mayor a 2

result = 5 != 2 #aqui seria 5 es disntinto q 2

result = 5 == 2 #aqui seria 5 es igual a 2




#Operadoreslogicos que son and y or
(Edad >= 18) and (licencia == true) => true

cursarEnOtra = True
Edad > 18 or cursarEnOtra => True

#para negar esta expresion se hace con not y resultado sera false pq lo estoy negando
cursarEnOtra = True
not(Edad > 18 or cursarEnOtra)


#Condicionales
puntuacion = if(input("ingrese una nota - (0-10)"))
if puntuacion > = 9:
    print("excelente")
elif puntuacion > = 8
    print("bien")
else:
    print("desaprobado")


#Range
range(stop) 10
range(start, stop) 
0
1
2
3
4
5
6
7
8
9 #Estos son los valores que trae y no muestra el 10, si quiero q muestre el 10, hago lo q esta abajo

range(stop) 11 #tengo q poner el 11
range(start, stop) 
0
1
2
3
4
5
6
7
8
9
10


range(stop)
range(start, stop) 2 - 11 # esta segunda final me va a decir el numero q quiero q empiece y hasta donde, aqui seria desde el 2 hasta el 10 pq es el numero q tego menos 1
range(start, stop, step) 2 - 11 -- 2  # de cuanto en cuanto quiero q esa sucesion d enumeris me aparezac, por ejemploempieza desde el 2, ahsta el 11 pero q vaya de 2 en 2
2
4
6
8
10


#FOR

for i in range(2, 11, 2): #aqui lo mismo, empeiza desde el 2 hasta 10 porq resta menos uno y va de dos en dos
    print(i)
  2
  4
  6
  8
  10


for i in range(5, 11, 2):
    print(i)
5
7
9

for i in range(11, 0, 1):
    print(i)
11
10
9
8
7
5
5
4
3
2
1

for i in range(11):
    if i == 5:
        break
    print(i)
0
1
2
3
4   #me cuenta 5 posiciones por eso muestra hasta el 4


for i in range(12):
    if i == 5:
        continue #como le dije que se continue cuenta las 5 posiciones, corta ahi y no muestra el 5 y continua
    print(i)
0
1
2
3
4
6
7
8
9
10
11


#WHILE
#a difrencia del for el while necesita de un contador, de algo q vaya sumando para q no entre en un bucle infinito

i = 1
while i <= 5:
    print(i) #si yo la variable i no la aumento, se me va a hacer un bucle infinito porq la i q es la variable iteradora vale 1 y 1 siempre va a ser menor a 5
1
1
1
1
1
1
1
1
1
#etc hay q sumarle a la variable
i = 1
while i <= 5: 
    print(i)  #con elprint se ve el 1 mas i mas 1 suman a 3
    i = i + 1 
1
2
3
4
5

#cuando se arma el blucle, te paras en la consola y ahi le das control c 




#tres tipos de estructura d edatos: lista, tuplas, diccionario, la diferencia entre ellas es q la tupa es inmutable

#LISTAS [] las listas empiezan por el indice 0, es decir "argentina" es la primera y emepzaria en 0 si hago un print, sale "Argentina"
mi_lista = ["Argentina", 200,True]
print(mi_lista[0])  #cuando lo corro en la consola debe aparecerme "Argentina"   

#si quiero añadir elemento a la lista, se hace de esta forma con append
mi_lista = ["Argentina", 200,True]
mi_lista.append(5000)
print(mi_lista[0]) 
#cuando corro consola aparece "Argentina", 200, true, 5000

#si quiero eliminar un elemnto de la lista, accedo al elemento remove
mi_lista = ["Argentina", 200,True]
mi_lista.append(5000)
print(mi_lista[0]) 

#si quiero insertar ar un elemnto de la lista, accedo a insert
mi_lista = ["Argentina", 200,True]
mi_lista.append(5000)
mi_lista.insert(1,"paises bajos")
print(mi_lista) 
#y en la consola debe aparecer "Argentina", "paises bajos", 200, true, 5000. paises bajo de segundo ya que es la posicion 1 y anrgentina la posicion 0



#TUPLAS () INMUTABLE
mi_tupla = ("Celeste", 200,"Rojo")
print(mi_tupla[1])
#en consola debe salirme el 200, porq es el q esta en la posicion 1, Celeste esta en la posicion 0
#como la tupla son inmutables, no puedo cambiar el 200 por 400, por ejemplo



#DICC {}
persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 34 
}
#si por ejemplo solo se coloca coma "," si quisiera seguir creando con la variable "persona"

persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 34 
}
print(persona["apellido"])    
#en la consola debe salir "Desconocido"


#si quiero acceder a todas claves, accedo al metodo keys
persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 34 
}    
print(persona.keys())    
print(persona.values())
#en la consola debe salir dict_keys "nombre", "apellido", "edad" dict_values "Jaime", "Desconocido", 34



#si quiero acceder a todos de un solo comando tengo la funcion items q me permite acceder a todos
persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 34 
}    
print(persona.keys())    
print(persona.values())
print(persona.items())
#en la consola debe salir dict_keys "nombre", "apellido", "edad" dict_values "Jaime", "Desconocido", 34 dict_items ("nombre", "Jaime") ("apellido", "Desconocido") ("edad", 34)


#practicas de LISTAS con FOR
mi_lista = ["Argentina", 200,True]
for i in mi_lista:
    print(i)
#En consola debe salir: "Argentina", 200,True




#FUNCIONES, bloque de codigo reutilizable a lo largo del programa
def saludo ():
    print("hola")
saludo()
#cuando lo corro en consola debe slairme el "Hola"
def salutdo ():
    print("hola")
saludo()
saludo() #como dijimos las funciones son reutilizables, vuelvo a colocar el saludo y en consola parece el "hola" dos veces


#nombre es el argumento y f lo q me va a permitir ejecutar varias tipos de datos en un misma linea de texto, el segundo {nombre} va entre llaves para dra e ntender q e sun variable
def saludo{ nombre }:
    print(f"Hola {nombre}")
saludo("Nati")
#en consola sale "Hola Nati"



#si quiero saludar a mas de una persona coloco así, y me slen los dos nombres en la consola
def saludo{ nombre }:
    print(f"Hola {nombre}")
saludo{"Nati"}
saludo{"Raul"}



#si quiero q me retorne algo la palabra reservada es return, cuando corro en la consola no me muestra nada, no veo nada pero si lo tengo, si quiero verlo tengo q ponerle el print, a continuacion mueestro los dos ejemplos sin y con print
def saludo{ nombre }:
    return f'Hola {nombre}'

saludo('Nati')



def saludo{ nombre }:
    return f'Hola {nombre}'

print(saludo('Nati'))


#CALCULADORA
def sumar( a , b ):
    return a + b

def calculadora_simple(operacion , a , b):
    if operacion == 'sumar':
        return sumar(a,b)
    else:
        return 'operacion no valida'
    
print(calculadora_simple('sumar7,3')) 
#cuando ejecuto, me sale 10   


#ERRORES son tres 'ZeroDivisionError', 'ValueError' y 'KeyError'

#ZeroDivisionError: Intentra dividir por cero
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print(f:'Error : No se puede dividir entre 0')


#ValueError: ingresar un dato con formato incorrecto
try:
    numero = int('abc')
except ValueError as e:
    print(f'Error : (e)')   
#en la consola aparece error porque abc no e sun numero entero 


#KeyError: al acceder a claves inexistentes en un diccionario
persona = {
    "nombre" : "Jaime",
    "edad" : 34 
}

try:
    print(persona['Desconocido'])
except KeyError as e:
    print('La clase no existe')
#En cosnola me debe salir 'La clase no existe' ya que no esta dentro de la variable 'persona'

























































