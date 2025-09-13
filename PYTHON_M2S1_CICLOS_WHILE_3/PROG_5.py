#PROGRAMA 5
#Sandra Denis Almejo Conteras
#Mostrar la pregunta ¿Deseas continuar [S] [N]?. Terminar hasta que escriba ninguno o NINGUNO
#Leer nombre de meses
respuesta="x"
while (respuesta!="ninguno") or (respuesta!="NINGUNO"):
    meses=(input("Ingresa un mes"))
    respuesta=input("¿Deseas continuar [S] [N]?")
    if(respuesta=="ninguno")or(respuesta=="NINGUNO"):
        break
print("Programa terminado")