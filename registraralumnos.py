lista_alumnos = []

while True:
    print("\n MENU")
    print("1. Registrar estudiante")
    print("2. Buscar estudiante por nombre")
    print("3. Listar estudiantes")
    print("4. Calcular promedio de calificaciones")
    print("5. Salir")

    Opcion = input("Elige una opción: ")

    if Opcion == "1":
        nombre = input("Ingresa el nombre del alumno: ")
        asignatura = input("Ingresa la asignatura: ")
        calificacion = float(input("Ingresa la calificación: "))
        alumno = (nombre, asignatura, calificacion)
        lista_alumnos.append(alumno)
        print("Estudiante registrado correctamente")

    elif Opcion == "2":
        buscar_alumno = input("Nombre del alumno a buscar: ")
        encontrado = False
        for alumn in lista_alumnos:
            if alumn[0] == buscar_alumno:
                print(f"Alumno encontrado:\n Nombre: {alumn[0]}, Asignatura: {alumn[1]}, Calificación: {alumn[2]}")
                encontrado = True
                break
        if not encontrado:
            print("Alumno no encontrado.")

    elif Opcion == "3":
        if len(lista_alumnos) == 0:
            print("No hay estudiantes registrados")
        else:
            print("Alumnos registrados:")
            for alumn in lista_alumnos:
                print(f"Nombre: {alumn[0]}, Asignatura: {alumn[1]}, Calificación: {alumn[2]}")

    elif Opcion == "4":
        if len(lista_alumnos) == 0:
            print("No hay alumnos registrados")
        else:
            suma = 0
            for alumn in lista_alumnos:
                suma += alumn[2]
            promedio = suma / len(lista_alumnos)
            print(f"El promedio de calificaciones es: {promedio}")

    elif Opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")














