#PROGRAMA 2
#Sandra Denis Almejo Conteras
#Mostrar la pregunta ¿Deseas continuar [S] [N]?. Terminar hasta que se presione n o N
#Leer nombres de ciudades
respuesta="x"
while (respuesta!="N") or (respuesta!="n"):
    ciudad=(input("Escribe el nombre de una ciudad"))
    respuesta=input("¿Deseas continuar [S] [N]?")
    if(respuesta=="N")or(respuesta=="n"):
        break
print("Programa terminado")