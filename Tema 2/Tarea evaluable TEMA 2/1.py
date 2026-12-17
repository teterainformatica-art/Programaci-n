#Función que muestra un menú y se repite mientras hasta que la opción sea S, si escribe cualquier otra cosa mostrará un mensaje de error y se repetirá
#También incluye la funcionalidad de la opción elegida
#Recibe las listas vacías con las que vamos a trabajar y el resultado de las funciones
def menu(lista_nombres, lista_puntos):
        print ("======Menú======") 
        print("R) Registrar puntuaciones de equipo")
        print("L) Listar equipos y su puntuación por fase")
        print("C) Clasificados por fase")
        print("S) Salir")
        print("================")
        opcion = input("elige una opción: ").upper()
        while opcion != "S" and opcion != "R" and opcion != "L" and opcion != "C":
            print("opción incorrecta, elige de nuevo:")
            opcion = input("elige una opción: ").upper()
        while opcion == "R" or opcion == "L" or opcion == "C":
            match opcion:
                case "R":
                    fase = input("en qué fase estás? (inicial/semifinal/final): ")
                    while fase != "inicial" and fase != "semifinal" and fase != "final":
                         fase = input("en qué fase estás? (inicial/semifinal/final): ")
                    res = registroPuntuaciones(fase, lista_nombres, lista_puntos)
                    lista_nombres = res[0]
                    lista_puntos = res[1]
                case "L":
                    fase = input("en qué fase estás? (inicial/semifinal/final): ")
                    while fase != "inicial" and fase != "semifinal" and fase != "final":
                        fase = input("en qué fase estás? (inicial/semifinal/final): ")
                    listarPuntuacionesEquipo(fase, lista_nombres, lista_puntos)
#                case "C":
#                    fase = input("en qué fase estás? (inicial/semifinal/final): ")
#                    while fase != "inicial" and fase != "semifinal" and fase != "final":
#                        fase = input("en qué fase estás? (inicial/semifinal/final): ")
#                    calculaClasificados(fase, lista_nombres, lista_puntos)
            opcion = input("elige una opción: ").upper()

#Funcion que registra los nombres de los equipos y sus puntos, (la cantidad varía según la fase) recibe la fase en la que está y las listas de nombres y puntos desde menú
#Devuelve listas de puntos y nombres
def registroPuntuaciones (fase, lista_nombres, lista_puntos):
    if fase == "inicial":
        for i in range (8):
            Nombre_equipo = input("dime el nombre del equipo:")
            lista_nombres.append(Nombre_equipo)
            puntos_equipo = input("dime los puntos del equipo:")
            lista_puntos.append(puntos_equipo)
    if fase == "semifinal":
        for i in range (4):
            Nombre_equipo = input("dime el nombre del equipo:")
            lista_nombres.append(Nombre_equipo)
            puntos_equipo = input("dime los puntos del equipo:")
            lista_puntos.append(puntos_equipo)
    if fase == "final":
        for i in range (2):
            Nombre_equipo = input("dime el nombre del equipo:")
            lista_nombres.append(Nombre_equipo)
            puntos_equipo = input("dime los puntos del equipo:")
            lista_puntos.append(puntos_equipo)
    print("================")
    print ("datos registrados correctamente")
    print("================")
    return [lista_nombres, lista_puntos]

#Funcion que pinta en pantalla los equipos y sus puntos pero si no están registrados previamente, mostrará un mensaje de error
#Recibe la fase en la que está y las listas de nombres y puntos desde menú
def listarPuntuacionesEquipo(fase, lista_nombres, lista_puntos):
    if len(lista_nombres) < 1:
        print("================")
        print(f"la fase {fase} no ha sido registrada")
        print("================")
    else:
        print("================")
        print (f"fase {fase}")
        print("================")
        for i in range (len(lista_nombres)):
            print (lista_nombres[i] + ":" + lista_puntos[i])

#Funcion que sirve para ver que equipos pasarán a la fase especificada teniendo en cuenta la cantidad de equipos que pasan a esa fase y los puntos que tienen
#Recibe  la fase en la que está y las listas de nombres y puntos desde menús
#Actualmente no funciona asi que te lo pongo en #
#def calculaClasificados(fase, lista_nombres, lista_puntos):
#    print("================")
#    print (f"clasificados para fase {fase}")
#    print("================")
    
#    if fase == "final":
#        for i in range(len(lista_puntos)):




lista_nombres = []
lista_puntos = []
menu(lista_nombres, lista_puntos)
