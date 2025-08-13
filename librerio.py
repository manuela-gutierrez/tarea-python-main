friends = []  # [ [id, nombre, telefono], ... ]
books = []    # [ [id, nombre, autor, disponible], ... ]
bookings = [] # [ [id_prestamo, id_amigo, id_libro, fecha_prestamo, fecha_devolucion], ... ]
 
while True:
    print("\n--- Menú ---")
    print("1. Registrar amigo")
    print("2. Registrar libro")
    print("3. Registrar préstamo")
    print("4. Devolver libro")
    print("5. Ver amigos")
    print("6. Ver libros")
    print("7. Ver préstamos")
    print("8. Salir")
    print("\nIDs disponibles actualmente:")
    print("Amigos:", [f[0] for f in friends])
    print("Libros:", [b[0] for b in books])
    print("Préstamos:", [p[0] for p in bookings])
    opcion = input("Seleccione una opción: ")
 
    if opcion == "1":
        id_friend = int(input("Id Amigo: "))
        name_friend = input("Nombre amigo: ")
        phone = input("Telefono: ")
        friends.append([id_friend, name_friend, phone])
 
    elif opcion == "2":
        id_book = int(input("Id libro: "))
        book_name = input("Nombre Libro: ")
        book_author = input("Autor: ")
        books.append([id_book, book_name, book_author, True])
 
    elif opcion == "3":
        if len(friends) == 0:
            print("No hay amigos registrados.")
            input("Presione Enter para continuar...")
            continue
        if len(books) == 0:
            print("No hay libros registrados.")
            input("Presione Enter para continuar...")
            continue
        id_book_loan = int(input("id prestamo: "))
        print("Amigos disponibles:", [f[0] for f in friends])
        id_friend = int(input("Buscar amigo por id: "))
        friend = None
        for f in friends:
            if f[0] == id_friend:
                friend = f
                break
        if not friend:
            print("Amigo no encontrado.")
            input("Presione Enter para continuar...")
            continue
        print("Libros disponibles:", [b[0] for b in books])
        id_book = int(input("Buscar libro por id: "))
        book = None
        for b in books:
            if b[0] == id_book:
                book = b
                break
        if not book:
            print("Libro no encontrado.")
            input("Presione Enter para continuar...")
            continue
        if not book[3]:
            print("El libro ya está prestado.")
            input("Presione Enter para continuar...")
            continue
        loan_date = input("Fecha préstamo (dia/mes/año): ")
        return_date = input("Fecha devolución (dia/mes/año): ")
        bookings.append([id_book_loan, id_friend, id_book, loan_date, return_date])
        book[3] = False
 
    elif opcion == "4":
        if len(bookings) == 0:
            print("No hay préstamos registrados.")
            input("Presione Enter para continuar...")
            continue
        print("Préstamos disponibles:", [p[0] for p in bookings])
        id_book_loan = int(input("Ingrese el id del préstamo para devolver el libro: "))
        prestamo = None
        for p in bookings:
            if p[0] == id_book_loan:
                prestamo = p
                break
        if not prestamo:
            print("Préstamo no encontrado.")
            input("Presione Enter para continuar...")
            continue
        id_book = prestamo[2]
        for b in books:
            if b[0] == id_book:
                b[3] = True
                print("Libro devuelto correctamente.")
                break
 
    elif opcion == "5":
        if len(friends) == 0:
            print("No hay amigos registrados.")
            input("Presione Enter para continuar...")
            continue
        print("Amigos registrados:")
        for f in friends:
            print("Id:", f[0], "| Nombre:", f[1], "| Teléfono:", f[2])
        input("Presione Enter para continuar...")
 
    elif opcion == "6":
        if len(books) == 0:
            print("No hay libros registrados.")
            input("Presione Enter para continuar...")
            continue
        print("Libros registrados:")
        for b in books:
            estado = "Disponible" if b[3] else "Prestado"
            print("Id:", b[0], "| Nombre:", b[1], "| Autor:", b[2], "| Estado:", estado)
        input("Presione Enter para continuar...")
 
    elif opcion == "7":
        if len(bookings) == 0:
            print("No hay préstamos registrados.")
            input("Presione Enter para continuar...")
            continue
        print("Préstamos registrados:")
        for p in bookings:
            print("Id préstamo:", p[0], "| Id amigo:", p[1], "| Id libro:", p[2], "| Fecha préstamo:", p[3], "| Fecha devolución:", p[4])
        input("Presione Enter para continuar...")
 
    elif opcion == "8":
        print("¡Hasta luego!")
        break
 
    else:
        print("Opción no válida.")

        