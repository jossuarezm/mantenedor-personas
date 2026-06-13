from controller.persona_controller import PersonaController

opcion = 0
controller = PersonaController() #CONSTRUCTOR

while opcion != 4:
    print("1.- ALMACENAR PERSONA")
    print("2.- LISTAR PERSONAS")
    print("3.- BUSCAR PERSONA")
    print("4.- SALIR")
    
    opcion = int(input("INGRESE OPCIÓN: "))
    
    if opcion == 1:
        controller.persona_almacenar()
    elif opcion == 2:
        controller.persona_listar()
    elif opcion == 3:
        controller.persona_buscar()