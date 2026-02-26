from Clases.Alumnos import Alumno
from Clases.Profesores import Profesor
class Ex_Alumnos(Alumno,Profesor):
    
    def __init__(self):
        super().__init__()
        self.titulo = ""
        
    def leerDatosExalumno(self):
       self.titulo = input("Título del exalumno: ")
       
    def mostrarDatosExalumno(self):
        print(self.titulo)