#PROGRAMA 4
#Sandra Denis Almejo Conteras
#Mostrar la pregunta ¿Deseas continuar [S] [N]?. Terminar hasta que se presione n o N
#Leer un numero y obtener su doble, mostrar el resultado al final
respuesta="x"
numero=0
doble=0
while (respuesta!="N") or (respuesta!="n"):
    numero=float(input("Ingresa un numero"))
    doble=numero*2
    print("El doble del numero insertado es",doble)
    respuesta=input("¿Deseas continuar [S] [N]?")
    if(respuesta=="N")or(respuesta=="n"):
        break
print("Programa terminado")