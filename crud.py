class Usuario:
    
    def __init__(self,nombre,apellido ,edad,correo):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.correo =correo

    def __str__(self):
        return f"Nombre:{self.nombre} Apellido:{self.apellido} Edad:{self.edad} Correo:{self.correo}"


class Sitema:
    def __init__(self):
        self.usuarios:list[Usuario] = []

    
    def crear_usuario (self,nombre,apellido,edad,correo):
        usuario = Usuario(nombre,apellido,edad,correo)
        self.agregar_usuario(usuario)


    def agregar_usuario (self,usuario):
        self.usuarios.append(usuario)


    def buscar_usuario_nombre(self,nombre):

        for i in range(len(self.usuarios)):
            if self.usuarios[i].nombre == nombre:
                return i
            


    def leer_datos(self,nombre):

        usuario_encontrado = self.buscar_usuario_nombre(nombre)
        print(self.usuarios[usuario_encontrado])



sistema = Sitema()      

sistema.crear_usuario("David","Rios","19","David Rios")











    




    


        

