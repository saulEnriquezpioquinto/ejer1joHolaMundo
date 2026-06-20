
import math

#Día 3: 30 días de programcion en python


edad = 32
altura = 1.67
complejo = 19 + 94j


"""Escribe un script que le pida al usuario que ingrese los lados a, b y c del triángulo. Calcula
el perímetro del triángulo (perímetro = a + b + c).
la actividad de la linea 36 a la linea 39 es 
una forma de calcular el area de un triangulo asu vez pide al usuario que ingrese la base y la 
altura del triangulo para calcular el area del mismo."""

base = int(input("ingrese la base del triangulo: "))
altura = int(input("ingrese la altura del triangulo: "))
area_of_triangle = (base * altura) / 2
print("el area del triangulo es: ", area_of_triangle, "metros cuadrados")



"""Escribe un script que le pida al usuario que ingrese los lados a, b y c del triángulo.
Calcula el perímetro del triángulo (perímetro = a + b + c).
la actividad de la linea 48 ala 52 es para calcular el perimetro de un triangulo pidiendo al
usuario ingresar datos de los lados de el triangulopara calcular el perimetro del mismo"""

lado_a = int (input ("ingrese el lado a del triangulo: "))
lado_b = int (input ("ingrese el lado b del triangulo: "))
lado_c = int (input ("ingrese el lado c del triangulo: "))
perimetro_of_triangle = lado_a + lado_b + lado_c
print("el perimetro del triangulo es: ", perimetro_of_triangle, "metros")


"""Obtén la longitud y el ancho de un rectángulo usando la instrucción. Calcula su área
(área = longitud x ancho) y su perímetro (perímetro = 2 x (longitud + ancho)).
la actividad de la linea 61 ala 67 es para calcular el area y el perimetro de un rectangulo
pideendo al usuario que ingrese la longitud y el area del rectamgulo para calcular el area y el
perimetro del mismo"""

longitud = int (input("ingrese la longitd del rectangulo: "))
ancho = int (input("ingrese el ancho del rectangulo: "))
area_of_rectangle = longitud * ancho
print ("el area del rectangulo es: ", area_of_rectangle, "metros cuadrados")

perimetro_of_rectangle = p =2 * (longitud + ancho)
print("el perimetro del rectangulo es: ", perimetro_of_rectangle, "metros")



"""Obtén el radio de un círculo usando la instrucción. Calcula el área (área = pi xr xr) 
y la circunferencia (c = 2 x pi xr) donde pi = 3.14.
de la linea 75 ala 79 es para calcular el area y la circunferencia de un circulo pidiendo al usuario
que ingrese el radio del perimetro del circulo para calcular el area y la circunferencia del mismo"""

radio = int (input ("ingrese el radio del circulo: "))
area_of_circle = 3.14 * radio **2
print("el area del circulo es: ", area_of_circle, "metros cuadrados")
circunference_of_circle = 2 * 3.14 * radio
print("la circunferencia del circulo es: ", circunference_of_circle, "metros")

#Calcula la pendiente, la intersección con el eje x y la intersección con el eje y de y = 2x -2

pendiente = 2

x_y =0
y_y = 2 * x_y -2

y_x =0
x_x = (y_x +2) / 2

print("pendiente (m): ", pendiente)
print("interseccion con eje y: ", y_y)
print("interseccion con eje x: ", x_x)

#La pendiente es (m = y2-y1/x2-x1). Calcula la pendiente y la distancia euclidiana entre el punto (2, 2) y el punto (6,10).

x1,y1 = 2,2
x2,y2 = 6,10

pendiente = (y2 -y1) / (x2 - x1)

distancia = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("pendiente: ", pendiente)
print("distancia euclidiana: ", distancia)

#Calcula el valor de y (y = x^2 + 6x + 9). Intenta usar diferentes valores de x y averigua para qué valor de x y será igual a 0.

def f(x):
    return x**2 + 6*x + 9

# Probar algunos valores
for x in [-5, -3, -1, 0, 1, 2]:
    print(f"x = {x}, y = {f(x)}")

# Encontrar el valor de x donde y = 0
x = -3
print("Cuando x =", x, "y =", f(x))


"""Encuentra la longitud de 'python' y 'dragon' y crea una declaración de comparación falsa.
la actividad de la linea 107 ala 116 es para encontrar la longitud de las palabras "python y 
dragon" y crear una declaracion de compracion falsa entre ambas palabras adicional a eso 
siempre que se hacen comparaciones  se pregunta  si una condicion es ==,!=.<,>.>=,<=,!>,<! 
para despues saber si es false o true"""

lenguaje = "python"
animal = "dragon"

print(len(lenguaje))
print(len(animal))

if len(lenguaje) != len(animal):
    print(True)
else:
    print(False)
    
"""Utilice el operador "and " para comprobar si "on" se encuentra tanto en "python" como en 
"dragon". """

    
lenguaje = "python"
animal = "dragon"
    
if "on" in lenguaje and "on" in animal:
        print("'on' esta en las dos palabras")
elif "on" in lenguaje:
    print("'on' solo esta en python")
elif "on" in animal:
    print("'on' solo esta en dragon")
else:
    print ("'on' no esta en ninguna d elas palabras")
    


"""Espero que este curso no esté lleno de jerga . Utilice el operador " in " para comprobar
si la oración contiene jerga ."""


oracion = "esperero que este curso este lleno de jerga"

if"jerga" in oracion:
    print("la palabra jerga  si esta en la oracion")
else:
    print("la palabra jerga no estsa en la oracion")
    
    
"""No hay "on" ni en dragón ni en pitón."""

serpiente = "piton"
animal = "dragon"


if "on" not in serpiente and "on" not in animal:
    print("la palabra'on' no esta en ninguna de las palabras ")

elif "on" in serpiente:
    print(False)
elif "on" in animal:
    print (False)
    
    
    """Encuentra la longitud del texto en Python y convierte el valor a float y 
    luego a string.(lo que hice fi hacer que el usuario ingrese un texto para 
    llevar a cabo el ejercicio)"""

input_text = input("Ingrese un texto: ")
longitud = len(input_text)
float_longitud = float(longitud)
string_longitud = str(longitud)
print("longitud y conversion del texto:",float_longitud,string_longitud)

"""Los números pares son divisibles por 2 y el resto es cero. ¿Cómo se comprueba si un número es par o impar 
usando Python?"""


"""input_numero = input("ingresa el numero:")
if int(input_numero) % 2 == 0:
    print("el numero es par")
else:
    print("el numero es impar")"""
    
    

"""Comprueba si la división entera de 7 entre 3 es igual al valor entero
convertido de 2,7. """

division = (7//3)
if division == 2:
        print("la divion esta bien")
else:
        print("la divicion esta mal")
        
        

"""Comprueba si el tipo de '10' es igual al tipo de 10.""" 

n = 10
nu = "10"
if type(n) == type(nu):
    print("n y nu son del mismo tipo de dato ")
else:
    print("n es numero entero y nu es string por ello no son del mismo tipo de dato")
            
            
"""Comprueba si int('9.8') es igual a 10. (no se puede ejecutar la instruccion tal cual por
que daria error ya que int es una palabra recervada, mejor es convertirla de float
(decimal) a entera para posteriormente hacer la comparacioin)"""

intes= (9.8)
num = 10
if intes == num:
    print("int y num son iguales")
else: print("int y num no son iguales, int es un float (decimal) y num es entero")
    
    
"""Escribe un script que le pida al usuario que ingrese las horas y la tarifa por hora. ¿Calcula el salario de la persona?
el detalle es que solo admite formato 24 hrs (horas cerradas)hay modulos como datatime
que ayuda para menejar fechas horas etc."""   

horaEntrada  = input("Ingresa hora de entrada formato 24 horas: ")
horaSalida = input("Ingresa la hora de salida formato 24 horas: ")
tarifaPorHora = 100
horasTrabajadas = int(horaSalida) - int(horaEntrada)
salario = horasTrabajadas * tarifaPorHora
print("Horas trabajadas: ", horasTrabajadas)
print("salario: ", salario)

"""Escribe un script que le pida al usuario que ingrese el número de años.
Calcula el número de segundos que una persona puede vivir. Supón que una persona puede
vivir cien años. nota:la edad de el usuario se guarda como string y en la segun line 
int la convierte a entero"""

años = input("Ingresa tu edad: ")
añosEnSegundos = int(años) * 365 * 24 * 60 * 60
print("hay", añosEnSegundos, "segundos en", años, "años")

"""exp= num_one ** num_two"""


for f in range (1,6):
    
    fila = [ f ** c for c in range (4)]
    print(f, *fila) 


