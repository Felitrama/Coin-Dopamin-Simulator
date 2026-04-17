import random
def tirarMoneda():
    nro=random.randint(1,2)
    if nro==1:
        return "cara"
    else:
        return "seca"
    
#MAIN
opcion = 0
contadorRacha=0
ultimoResultado = str

while opcion!=2:
    opcion=int(input("1. Jugar 2.Salir: "))
    while opcion!=1 and opcion!=2:
        print("Valor incorrecto.")
        opcion=int(input("1. Jugar 2.Salir: "))
    if opcion==1:
        resultadoActual = tirarMoneda()
        if resultadoActual=="cara":
            print("Sacaste Cara!")
        else:
            print("Sacaste Seca!")
        if resultadoActual==ultimoResultado:
            contadorRacha=contadorRacha+1
        else:
            contadorRacha=1
            ultimoResultado=resultadoActual
        if contadorRacha>1:
            print("Llevas una racha de: ",contadorRacha)
    else:
        print("Fin del programa")
        print("Terminaste con una racha de: ",contadorRacha)