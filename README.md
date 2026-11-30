
# ejercicios_programacion
# `MINIPROYECTO.py`

> Archivo fuente: [`MINIPROYECTO.py`](https://github.com/debtorres000/ejercicios_programacion/blob/MINIPROYECTO/MINIPROYECTO.py)

## Código de Python

```python
##Sistema de calificaciones
#1. Registrar estudiante
##POR VERIFICAR: PROMEDIO MINIMO APROBATORIO
#Matricula unica; calificaciones de 0 a 10; Volver a solicitar calif err
#Calcula promedio y determinar estatus; Almacenar en archivo
ARCHIVO = "registro.txt"
promedio_minimo = 6.0

def leer_lista():
    lista = []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")
                if len(datos) == 7:
                    lista.append(datos)
    except FileNotFoundError:
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            pass
    return lista


def guardar_alumno(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for registro in lista:
            f.write(",".join(str(dato) for dato in registro) + "\n")


def registrar_estudiante():
    lista = leer_lista()
    print("\n===Registro de estudiantes===")

    matricula = input("Digite la matrícula del alumno: ").strip()

    for registro in lista:
        if (registro[0]) == matricula:
            print("Ésta matrícula ya está registrada.")
            return

    nombre = input("Nombre del alumno: ")
    calificaciones = []

    while len(calificaciones) < 3:
        try:
            calificacion = float(input(f"Ingrese la calificación del parcial {len(calificaciones)+1}: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue

        if 0 <= calificacion <= 10:
            calificaciones.append(calificacion)
        else:
            print("Esta calificación no es válida. Intente de nuevo.")

    parcial_1 = calificaciones[0]
    parcial_2 = calificaciones[1]
    parcial_3 = calificaciones[2]

    promedio = int(((parcial_1 + parcial_2 + parcial_3) / 3) * 100) / 100.0
    estatus = "NO APROBADO" if promedio < promedio_minimo else "APROBADO"

    nuevo_alumno = [
        matricula,
        nombre,
        parcial_1,
        parcial_2,
        parcial_3,
        round(promedio, 2),
        estatus,
    ]

    lista.append(nuevo_alumno)
    guardar_alumno(lista)
    print("El alumno fue registrado con éxito.")


def consultar_estudiantes():
    lista = leer_lista()
    print("REGISTRO COMPLETO DE ESTUDIANTES\n")
    if len(lista) == 0:
        print("No hay alumnos registrados.")
    else:
        print("MATRICULA | NOMBRE | PARCIAL 1 | PARCIAL 2 | PARCIAL 3 | PROMEDIO | ESTATUS")
        for registro in lista:
            print(" | ".join(str(dato) for dato in registro))


def buscar_estudiante():
    print("\n--- Buscar estudiante---")
    matricula_buscar = input("Ingresa la matrícula del estudiante: ").strip()
    matriz = leer_lista()
    encontrado = False
    for i in range(len(matriz)):
        if matriz[i][0] == matricula_buscar:
            print("\nEstudiante encontrado:")
            print("Matrícula:", matriz[i][0])
            print("Nombre completo:", matriz[i][1])
            print("Parcial 1:", matriz[i][2])
            print("Parcial 2:", matriz[i][3])
            print("Parcial 3:", matriz[i][4])
            print("Promedio final:", matriz[i][5])
            print("Estatus:", matriz[i][6])
            encontrado = True
            break

    if not encontrado:
        print("No se encontró ningún registro con esa matrícula.")


def actualizar_calificaciones():
    print("\n--- Actualizar calificaciones ---")
    matricula_buscar = input("Ingresa la matrícula del estudiante a actualizar: ").strip()
    matriz = leer_lista()
    encontrado = False
    for i in range(len(matriz)):
        if matriz[i][0] == matricula_buscar:
            encontrado = True
            print("Estudiante:", matriz[i][1])
            calificaciones = []
            while len(calificaciones) < 3:
                try:
                    calificacion = float(input(f"Ingrese la calificación del parcial {len(calificaciones)+1}: "))
                except ValueError:
                    print("Ingrese un número válido.")
                    continue

                if 0 <= calificacion <= 10:
                    calificaciones.append(calificacion)
                else:
                    print("Esta calificación no es válida. Intente de nuevo.")

            p1 = calificaciones[0]
            p2 = calificaciones[1]
            p3 = calificaciones[2]

            promedio = int(((p1 + p2 + p3) / 3) * 100) / 100.0
            estatus = "NO APROBADO" if promedio < promedio_minimo else "APROBADO"

            matriz[i][2] = p1
            matriz[i][3] = p2
            matriz[i][4] = p3
            matriz[i][5] = promedio
            matriz[i][6] = estatus
            break

    if encontrado:
        with open(ARCHIVO, "w") as archivo:
            for i in range(len(matriz)):
                linea = f"{matriz[i][0]},{matriz[i][1]},{matriz[i][2]},{matriz[i][3]},{matriz[i][4]},{matriz[i][5]},{matriz[i][6]}\n"
                archivo.write(linea)
        print("Calificaciones actualizadas correctamente")
    else:
        print("No se encontró ningún registro con esa matrícula.")


def consultar_estadisticas():
    lista = leer_lista()
    Estudiantes_To = len(lista)
    if Estudiantes_To == 0:
        print("No hay estudiantes")
        return
    Aprobados = 0
    No_Aprobados = 0
    Suma_Promedios = 0
    for estudiante in lista:
        estatus = estudiante[6]
        if estatus == "APROBADO":
            Aprobados += 1
        else:
            No_Aprobados += 1
        promedio_estudiante = float(estudiante[5])
        Suma_Promedios += promedio_estudiante
    Prom_Gen = int((Suma_Promedios / Estudiantes_To) * 100) / 100.0

    print("Estadísticas")
    print("Total de estudiantes: ", Estudiantes_To)
    print("Cantidad de aprobados:", Aprobados)
    print("Cantidad de no aprobados:", No_Aprobados)
    print("Promedio general del grupo:", Prom_Gen)


def menu_principal():
    while True:
        print("SISTEMA DE CONTROL DE CALIFICACIONES")
        print("1. Registrar estudiante")
        print("2. Consultar estudiantes")
        print("3. Buscar estudiante")
        print("4. Actualizar calificaciones")
        print("5. Consultar estadísticas del grupo")
        print("6. Salir")

        opc = input("Seleccione una opción: ")

        match opc:
            case "1":
                registrar_estudiante()
            case "2":
                consultar_estudiantes()
            case "3":
                buscar_estudiante()
            case "4":
                actualizar_calificaciones()
            case "5":
                consultar_estadisticas()
            case "6":
                print("Saliendo del programa. ¡Hasta luego!")
                break
            case _:
                print("Opción no válida. Intente de nuevo.")
