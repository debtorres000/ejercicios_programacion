##Sistema de calificaciones
#1. Registrar estudiante
##POR VERIFICAR: PROMEDIO MINIMO APROBATORIO
#Matricula unica; calificaciones de 0 a 10; Volver a solicitar calif err
#Calcula promedio y determinar estatus; Almacenar en archivo
ARCHIVO = "registro.txt"

def leer_lista():
    lista = []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")
                if len(datos) == 5:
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

    try:
        matricula = int(input("Digite la matrícula del alumno: "))
    except ValueError:
        print("La matrícula debe ser un número.")
        return

    for registro in lista:
        if int(registro[0]) == matricula:
            print("Ésta matrícula ya está registrada.")
            return

    nombre = input("Nombre del alumno: ")
    calificaciones = []
    while len(calificaciones) < 3:
        try:
            calificacion = int(input("Ingrese la calificación a registrar: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue
        if calificacion < 0 or calificacion > 10:
            print("Ésta calificación no es válida. Intente de nuevo")
        else:
            calificaciones.append(calificacion)

    promedio = sum(calificaciones) / len(calificaciones)
    estatus = "NO APROBADO" if promedio < 7 else "APROBADO"

    nuevo_alumno = [
        matricula,
        nombre,
        ";".join(str(c) for c in calificaciones),
        round(promedio, 2),
        estatus,
    ]
    lista.append(nuevo_alumno)
    guardar_alumno(lista)
    print("El alumno fue registrado con éxito.")

ARCHIVO = "registro.txt"


def buscar_estudiante():
    print("\n--- Buscar estudiante---")
    matricula_buscar = input("Ingresa la matrícula del estudiante: ")

    matriz = []
    with open(ARCHIVO, "r") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            fila = [
                datos[0],
                datos[1],
                float(datos[2]),
                float(datos[3]),
                float(datos[4]),
                float(datos[5]),
                datos[6],
            ]
            matriz.append(fila)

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
    matricula_buscar = input(
        "Ingresa la matrícula del estudiante a actualizar: "
    )

    matriz = []
    with open(ARCHIVO, "r") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            fila = [
                datos[0],
                datos[1],
                float(datos[2]),
                float(datos[3]),
                float(datos[4]),
                float(datos[5]),
                datos[6],
            ]
            matriz.append(fila)

    encontrado = False
    for i in range(len(matriz)):
        if matriz[i][0] == matricula_buscar:
            encontrado = True
            print("Estudiante:", matriz[i][1])

            p1 = float(input("Nueva calificación Parcial 1 (0-10): "))
            while p1 < 0 or p1 > 10:
                print("Error: La calificación debe estar entre 0 y 10.")
                p1 = float(input("Nueva calificación Parcial 1 (0-10): "))

            p2 = float(input("Nueva calificación Parcial 2 (0-10): "))
            while p2 < 0 or p2 > 10:
                print("Error: La calificación debe estar entre 0 y 10.")
                p2 = float(input("Nueva calificación Parcial 2 (0-10): "))

            p3 = float(input("Nueva calificación Parcial 3 (0-10): "))
            while p3 < 0 or p3 > 10:
                print("Error: La calificación debe estar entre 0 y 10.")
                p3 = float(input("Nueva calificación Parcial 3 (0-10): "))

            promedio = round((p1 + p2 + p3) / 3, 2)
            if promedio >= 6.0:
                estatus = "Aprobado"
            else:
                estatus = "No aprobado"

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


while True:
    print("\nSistema de calificaciones de un grupo")
    print("1. Registrar a un alumno")
    print("2. Salir")

        opc = int(input("SELECCIONE: "))

    if opc == 1:
        registrar_estudiante()
    elif opc == 2:
        print("Hasta luego.")
        break
    else:
        print("Opción no válida.")
