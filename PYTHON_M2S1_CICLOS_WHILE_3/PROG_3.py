#PROGRAMA 3
#Sandra Denis Almejo Conteras
#Mostrar la pregunta ¿Deseas continuar [S] [N]?. Terminar hasta que se presione n o N
#Leer calificaciones y obtner el promedio
respuesta="x"
suma=0
contador=0
divi=0
while (respuesta!="N") or (respuesta!="n"):
    cal=float(input("Inserta una calificacion"))
    contador=contador+1
    suma=suma+cal
    respuesta=input("¿Deseas continuar [S] [N]?")
    if(respuesta=="N")or(respuesta=="n"):
        break
divi=suma/contador
print("El promedio de las calificaciones insertadas es",divi)
print("Programa terminado")