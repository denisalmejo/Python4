#PROGRAMA 1
#Sandra Denis Almejo Conteras
#Mostrar la pregunta ¿Deseas continuar [S] [N]?. Termina hasta que se presione n o N
respuesta="x"
while (respuesta!="N") or (respuesta!="n"):
    respuesta=input("¿Deseas continuar [S] [N]?")
    if(respuesta=="N")or(respuesta=="n"):
        break
print("Programa terminado")