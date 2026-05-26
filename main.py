from curso import *
from estudiante import *
from facultad import *
from excepciones import *


facultad = Facultad()




def crear_estudiante():

    try:
        print("\n NUEVO ESTUDIANTE ")

        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        matricula = input("Matrícula: ")
        carrera = input("Carrera: ")

        estudiante = Estudiante(
            nombre,
            apellido,
            matricula,
            carrera
        )

        facultad.agregar_estudiante(estudiante)

        print("Estudiante agregado")

    except Exception as e:
        print(f"Error: {e}")


def crear_curso():

    try:

        print("\n===== NUEVO CURSO =====")

        nombre = input("Nombre del curso: ")
        codigo = input("Código del curso: ")
        profesor = input("Profesor: ")

        capacidad = int(
            input("Capacidad máxima: ")
        )

        curso = Curso(
            nombre,
            codigo,
            profesor,
            capacidad
        )

        facultad.agregar_curso(curso)

        print("Curso agregado")

    except ValueError:
        print(
            "La capacidad debe ser numérica"
        )

    except CapacidadInvalida as e:
        print(f"\n❌ {e}")

    except Exception as e:
        print(f"\n❌ Error: {e}")


def buscar_estudiante(matricula):

    for estudiante in facultad.estudiantes:

        if estudiante.matricula == matricula:
            return estudiante

    raise EstudianteNoEncontrado(
        "Estudiante no encontrado"
    )


def buscar_curso(codigo):

    for curso in facultad.cursos:

        if curso.codigo == codigo:
            return curso

    raise CursoNoEncontrado(
        "Curso no encontrado"
    )


def inscribir_estudiante():

    try:

        print("\n===== INSCRIPCIÓN =====")

        matricula = input(
            "Ingrese matrícula: "
        )

        codigo = input(
            "Ingrese código del curso: "
        )

        estudiante = buscar_estudiante(matricula)

        curso = buscar_curso(codigo)

        estudiante.inscribirse(curso)

        print("\n✅ Inscripción realizada")

    except (
        EstudianteNoEncontrado,
        CursoNoEncontrado,
        EstudianteYaInscripto,
        CupoCompleto
    ) as e:

        print(f"\n❌ {e}")

    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")


def baja_curso():

    try:

        print("\n===== BAJA DE CURSO =====")

        matricula = input(
            "Ingrese matrícula: "
        )

        codigo = input(
            "Ingrese código del curso: "
        )

        estudiante = buscar_estudiante(matricula)

        curso = buscar_curso(codigo)

        estudiante.darse_baja(curso)

        print("\n✅ Baja realizada")

    except (
        EstudianteNoEncontrado,
        CursoNoEncontrado,
        EstudianteNoInscripto
    ) as e:

        print(f"\n❌ {e}")

    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")


def mostrar_cursos():
    facultad.mostrar_cursos()


def mostrar_estudiantes():
    facultad.mostrar_estudiantes()




while True:
    print(" SISTEMA DE FACULTAD ")
    

    print("1. Agregar estudiante")
    print("2. Agregar curso")
    print("3. Inscribir estudiante")
    print("4. Dar de baja curso")
    print("5. Mostrar cursos")
    print("6. Mostrar estudiantes")
    print("7. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_estudiante()

    elif opcion == "2":
        crear_curso()

    elif opcion == "3":
        inscribir_estudiante()

    elif opcion == "4":
        baja_curso()

    elif opcion == "5":
        mostrar_cursos()

    elif opcion == "6":
        mostrar_estudiantes()

    elif opcion == "7":
        print("Saliendo del sistema")
        break

    else:
        print("Opción inválida")