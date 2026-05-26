

from excepciones import (
    EstudianteYaInscripto,
    EstudianteNoInscripto
)


class Estudiante:

    def __init__(
        self,
        nombre,
        apellido,
        matricula,
        carrera
    ):

        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.carrera = carrera

        self.cursos = []
        
    def inscribirse(self, curso):

        if curso in self.cursos:
            raise EstudianteYaInscripto(
                f"{self.nombre} ya está inscripto "
                f"en {curso.nombre}"
            )

        curso.agregar_estudiante(self)

        self.cursos.append(curso)

    def darse_baja(self, curso):

        if curso not in self.cursos:
            raise EstudianteNoInscripto(
                f"{self.nombre} no está inscripto "
                f"en {curso.nombre}"
            )

        curso.eliminar_estudiante(self)

        self.cursos.remove(curso)

    def mostrar_info(self):

        print("\n====================")
        print(
            f"Estudiante: "
            f"{self.nombre} {self.apellido}"
        )

        print(f"Matrícula: {self.matricula}")
        print(f"Carrera: {self.carrera}")

        if self.cursos:

            print("Cursos inscriptos:")

            for curso in self.cursos:
                print(f"- {curso.nombre}")

        else:
            print("No posee cursos")