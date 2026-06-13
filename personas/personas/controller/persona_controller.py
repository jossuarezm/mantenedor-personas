from model.persona import Persona

class PersonaController:
    def __init__(self):
        self.lista_personas = []
        
    def persona_almacenar(self):
        persona = model.persona.Persona() # ACÁ TENEMOS UNA PERSONA VACÍA
        
        persona.rut = input("INGRESE RUT: ")
        persona.nombre = input("INGRESE NOMBRE: ")
        persona.edad = int(input("INGRESE EDAD: "))
        persona.correo = input("INGRESE CORREO: ")
        
        self.lista_personas.append(persona)
        print("PERSONA ALMACENADA CORRECTAMENTE")
        
    def persona_listar(self):
        for persona in self.lista_personas:
            print(persona.rut)
            print(persona.nombre)
            print(persona.correo)
            print("")
    
    def persona_buscar(self):
        rut = input("ingrese rut a buscar: ")
        validador = False
        
        for persona in self.lista_personas:
            if rut == persona.rut:
                print(persona.nombre)
            
    
        