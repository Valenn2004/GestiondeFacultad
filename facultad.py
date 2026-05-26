class Facultad:


    def __init__(self):
        self.estudiantes = []
        self.cursos = []

    def agregar_estudiante(self, estudiante):

        for e in self.estudiantes:
            if e.matricula == estudiante.matricula:
                raise Exception("❌ Ya existe un estudiante con esa matrícula")

        self.estudiantes.append(estudiante)

    def agregar_curso(self, curso):
        self.cursos.append(curso)

    def mostrar_estudiantes(self):

        print("\n===== ESTUDIANTES =====")

        if not self.estudiantes:
            print("No hay estudiantes")
            return

        for estudiante in self.estudiantes:
            estudiante.mostrar_info()

    def mostrar_cursos(self):

        print("\n===== CURSOS =====")

        if not self.cursos:
            print("No hay cursos")
            return

        for curso in self.cursos:
            curso.mostrar_info()