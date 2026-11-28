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


while True:
    print("\nSistema de calificaciones de un grupo")
    print("1. Registrar a un alumno")
    print("2. Salir")
    try:
        opc = int(input("SELECCIONE: "))
    except ValueError:
        print("Opción no válida.")
        continue

    if opc == 1:
        registrar_estudiante()
    elif opc == 2:
        print("Hasta luego.")
        break
    else:
        print("Opción no válida.")