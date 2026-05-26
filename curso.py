
from excepciones import (
    CupoCompleto,
    CapacidadInvalida
)


class Curso:

    def __init__(
        self,
        nombre,
        codigo,
        profesor,
        capacidad_maxima
    ):

        if capacidad_maxima <= 0:
            raise CapacidadInvalida(
                "La capacidad debe ser mayor a 0"
            )

        self.nombre = nombre
        self.codigo = codigo
        self.profesor = profesor
        self.capacidad_maxima = capacidad_maxima

        self.estudiantes = []

    def agregar_estudiante(self, estudiante):

        if len(self.estudiantes) >= self.capacidad_maxima:
            raise CupoCompleto(
                f"No hay cupos en {self.nombre}"
            )

        self.estudiantes.append(estudiante)

    def eliminar_estudiante(self, estudiante):
        self.estudiantes.remove(estudiante)

    def cupos_disponibles(self):
        return self.capacidad_maxima - len(self.estudiantes)

    def mostrar_info(self):

        print("\n====================")
        print(f"Curso: {self.nombre}")
        print(f"Código: {self.codigo}")
        print(f"Profesor: {self.profesor}")
        print(f"Inscriptos: {len(self.estudiantes)}")
        print(f"Cupos disponibles: {self.cupos_disponibles()}")

        if self.estudiantes:

            print("Estudiantes:")

            for estudiante in self.estudiantes:
                print(
                    f"- {estudiante.nombre} "
                    f"{estudiante.apellido}"
                )

        else:
            print("Sin estudiantes")