import math

#'Día 2: 30 días de programcion en python'.

#Si lo que quieres es imprimir varias variables, primero debes declararlas y luego pasarlas a print():

nombre= "Saul"
apellido="Enriquez"
nombre_completo="Saul Enriquez Pioquinto"
pais="Mexico"
ciudad="ciudad de Mexico"
edad= 32
año=1994
is_married="si"
is_true="casado"
is_light_on="si"

print(nombre,apellido,nombre_completo,pais,ciudad,edad,año,is_married,is_true,is_light_on)

print(type(nombre))
print(type(apellido))
print(type(nombre_completo))
print(type(pais))
print(type(ciudad))
print(type(edad))
print(type(año))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

"""la funcion len se usa para obtener la longitud de una cadena de texto
la longitud se refire a la cantidad de caracteres que tiene una 
cadena de texto incluyendo los espacios en blanco, para usar la 
funcion len se escribe print(len(varible)) y dentro de los parentecis la variable 
que quieres medir o saber su longitud """

len(nombre)
print(len(nombre))
print(len(apellido))

nombre="Saul"
apellido="Enriquez"

if len(nombre) > len(apellido):
    print("el nombre es mas largo que el apellido")
elif len(nombre) < len(apellido):
    print("el apellido es mas largo que el nombre")
else:
    print("el nombre y el apellido tiene la misma longitud")
    
    # de la linea 50 a la 60 wso  aparte de la actividad que  hago
edad_1=40
edad_2=19
if edad_1 > edad_2:
    
    print("edad_1 es mayor que edad_2")

elif edad_1 < edad_2:
    print("edad_2 es menor que edad_1")

else:
    print("edad_2 es igual a edad_1")


num_one = 5
num_two = 4

total = num_one + num_two #este operador "+" suma de manera normal 
producto =num_two - num_one #este operdaor"-" resta de manera normal
producto2 = num_two * num_one #este operador "*" multiplica de manera normal 
division = num_two / num_one #este operador "/"divide de manera normal y te da como resultado el cociente
resto= num_two % num_one #este operador "% division modular" te divide de manera normal pero solo te da como resultado el residuo de la division
exp= num_one ** num_two #este operador "**" eleva a la potencia un numero por otro numero ejemplo 2 ** 3= 8 por que 2*2*2 = 8
floor_division= num_one // num_two #devuelve solo la parte entera del cociente (descarta los decimales).
radio= 30 #linea 75 y 76 es para calcular el area de un circulo con radio de 30 metros
radio = math.sqrt(radio / math.pi)
radio= 10 #la linea 77 y 78 es para calcular el area de un circulo con radio de 10 metrios
area_of_circle = math.pi * radio ** 2
radio= 50 #la linea 78 y79 es para calcular la circunferesncia de un circulo con radio de 50 metros
area_of_circle = 2 * math.pi * radio

print( "total: ", total)
print("producto:", producto)
print("producto2: ", producto2)
print("division: ", division)
print("resto", resto)
print("exp:", exp)
print("floor_division:", floor_division)
print("el radio es:" , radio, "metros")
print("el area del circulo es: ", area_of_circle, "metros cuadrados")
print("el area de un circulo con radio de 50 mts es: ", area_of_circle, "metros cuadrados")

total= num_one + num_two
print("total", total)#suma de las variables de la linea 65 y 66

diff = num_two - num_one
print("diff", diff)#resta de las variables de la linea 65 y 66

Producto = num_one * num_two
print("Producto",Producto)#multiplicacion de las variables de la linea 65 y 66

division = num_one / num_two
print("division", division)#divicion de las varibles de la linea 65 y 66

resto = num_two % num_one
print("resto", resto)#resto (% en python se llama modulo te muestra el residuo de la division) de la division de las variables de la linea 65 y 66 

exp = num_one ** num_two
print("exp", exp) #exponenciacionde (** en python eleva un numero a una potencia y te da el resultado) las variables de la linea 65 y 66

floor_division = num_one // num_two
print("floor_divicion", floor_division)#(// em python se llama floor_division y te da como resultado solo la parte entera del cosinete de la division siempre al entero menor sin importar que sea negativo ) de las variables de la linea 65 y 66

diametro = 30
radio = diametro / 2
print("el radio es: ", radio, "metros")#calcula el radio de un circulo con un diametro de 30 metros 

area_of_circle = math.pi * radio ** 2
print("el area del circulo es  :", radio,area_of_circle,"metros cuadrados")

radio = float(input("ingresa el radio del circulo: "))
circumference_of_circle = 2 * math.pi * radio
print("la circunferencia del circulo es:", circumference_of_circle,"metros")
