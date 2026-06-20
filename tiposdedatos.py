"""keywords(son las palabras recervadas de python
no se pueden usar como nombres de variables,funciones oclases.)

False               class               from                or
None                continue            global              pass
True                def                 if                  raise
and                 del                 import              return
as                  elif                in                  try
assert              else                is                  while
async               except              lambda              with
await               finally             nonlocal            yield
break  
Son palabras que ya tienen un significado especial en el lenguaje y 
no puedes usarlas como nombres de variables, funciones o clases. 
Python las reconoce como parte de su sintaxis.

- if, else, elif → para condiciones.
- for, while, break, continue → para ciclos.
- class, def, return → para definir clases y funciones.
- True, False, None → valores especiales.
- import, from, as → para importar módulos.

- try, except, finally, raise → para manejo de errores.
"try" intenta ejecutar, "except" captura errores, "finally" siempre corre, 
"raise" lanza un error manualmente."""


print(type (10 ))  
print(type (9.8 ))
print(type(3.14 ))
print(type(4 - 4j ))
print(type(["asabeneh ","python ","filandia "]))
print(type("asabeneh "))
print(type("python "))
print(type("filandia "))
print(type("saul "))
print(type("enriquez "))
print(type("mexico "))

#booleano

x=(18)
y=(17)

if x>=18:
    print("es mayor ")
else:
    print("es menor ")

if y<= 17:
    print("es menor")
else:
    print("es mayor")

#lista sabes que es lista por que lleva corchetes [] y se puede modificar su contenido, se puede agregare elementos o eliminar elementos
lista=["mango", "fresa", "manzana", "durazno", "platano"]
print(lista )

#tupla sabes que es tupla por que lleva parentesis () y no se puede modificar su contenido,no se puede agregar elementos ni modificar elementos y es inmutable "significa"( que no se puede modificar )

_mi_tupla=("Saul","Enriquez", "Soy de Mexico")
print(_mi_tupla)


#conjunto sabes que es conjunto por que lleva llaves {} no tiene un orden fijo y no permite elementos duplicados
numeros={1,1,1,2,2,23,4,5,6,78,23,11,31,31,5,6,7,8,9,9,9,9,21,15,25,26}
print(numeros)

#diccionario 

#dicconario sbaes que es un diccionario por que lleva llavez {} y es una collecion de pares de clave y valor, cada clave es unica y se utilizan para acceder a los valores asociados a ellos.

tienda= {
            
    "fritura": "papas"}
print(tienda)

verduleria={

    "fruta":"manzanas"}
print(verduleria)

#complex sabes que es complex por que lleva la letra j y se utiliza para representar nuemeros complejos en matematicas, se compone de su parte real y su parte imaginaria, la parte real se representa con un nuemero y la parte imaginaria se representa con un numero seguido de la letra j. el mas (+) se usa para unir la parte real y la parte imaginaria, indicas que operacion que quieres que haga escribiendola en print y dentro de los parentesis escribes el signo de  la operacion que quieres que haga, por ejemplo si quieres restar dos nuemeros complejos escribes print(n-w) como en el siguiente ejemplo:

n=25 + 58j
w=76 +34j

print(n-w)

#actividad del dia 1 es de la linea 94 ala 100. Calcula la distancia euclidiana entre (2, 3) y (10, 8).

import math

punto1=(2,3)
punto2=(10,8)

distancia=math.hypot(punto2[0]-punto1[0], punto2[1]-punto1[1])
print(distancia)
