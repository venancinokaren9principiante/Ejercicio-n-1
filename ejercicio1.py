class persona():
    def __init__(self, nombre, apellido, edad, correo):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.correo = correo 

    def __str__(self):
        return f"""Clase: Persona
    Nombre = {self.nombre} 
    Apellido = {self.apellido}
    Edad = {self.edad} 
    Correo = {self.correo}      
"""
    def __repr__(self):
        return f"""Clase: Persona
    Nombre = {self.nombre} (string) - not null
    Apellido = {self.apellido} (string) - not null
    Edad = {self.edad} (integer) - not null
    Correo = {self.correo} (string) - not null 
"""
persona1 = persona("Karen", "Venancino", 22, "tugatita@gmail.com")

print(persona1)
print(repr(persona1))

