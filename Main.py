from Clases.Alumnos import Alumno
from Clases.Profesores import Profesor
from Clases.Ex_Alumnos import Ex_Alumnos
def main():
    #Aplicacion de la Herencia
    #alumno = Alumno() 
    #alumno.leerDatosPersona() 
    #alumno.leerDatosAlumno() 
    #alumno.mostrarDatosPersona() 
    #alumno.mostrarDatosAlumno() 
    #prof = Profesor() 
    #prof.leerDatosProfesor() 
    #prof.mostrarDatosProfesor() 
    #Aplicacion de Herencia Multiple
    exa = Ex_Alumnos() 
    exa.leerDatosPersona() 
    exa.leerDatosAlumno() 
    exa.leerDatosProfesor() 
    exa.leerDatosExalumno() 
    print("********************") 
    exa.mostrarDatosPersona() 
    exa.mostrarDatosAlumno() 
    exa.mostrarDatosProfesor() 
    exa.mostrarDatosExalumno() 
if __name__ == "__main__":
    main()