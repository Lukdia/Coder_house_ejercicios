class Alumno:

    def __init__(self, nombre:str , dni:int ):
        self.nombre = nombre
        self.dni = dni
        self.nota_uno = 0
        self.nota_dos = 0


    def get_datos(self):
        print("<----- DATOS DEL ALUMNO ----->")
        print(f"Nombre: {self.nombre}")
        print(f"DNI: {self.dni}")
        print(f"Nota uno: {self.nota_uno}")
        print(f"Nota dos: {self.nota_dos}")
        print()

    def __str__(self):
        return f"Nombre: {self.nombre} , DNI: {self.dni} , Nota uno: {self.nota_uno} , Nota dos: {self.nota_dos}"    


        
    

alumno_uno = Alumno("Pepe" , 22987123 )


alumno_uno.get_datos()