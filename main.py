usuarios = []

while True:
    print("\n--- User Registration System ---")
    print("1. Ver usuarios")
    print("2. Registrar usuario")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        if len(usuarios) == 0:
            print("No hay usuarios registrados")
        else:
            for i, usuario in enumerate(usuarios):
                print(f"{i+1}. Nombre: {usuario['nombre']}, Email: {usuario['email']}")

    elif opcion == "2":
        nombre = input("Nombre: ")
        email = input("Email: ")

        usuarios.append({
            "nombre": nombre,
            "email": email
        })

        print("Usuario registrado")

    elif opcion == "3":
        print("Adiós")
        break

    else:
        print("Opción inválida")