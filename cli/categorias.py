from services.categoria_service import(crear_categoria_service, obtener_categorias, obtener_categorias_por_id, actualizar_categoria_service, desactivar_categoria_service)

def menu_categorias():
    print("\n===== GESTIÓN DE CATEGORÍAS =====")
    print("1. Crear categoria")
    print("2. Listar categorias")
    print("3. Buscar categoria")
    print("4. Actualizar categoria")
    print("5. Desactivar categoria")
    print("6. Volver al menú principal")

def ejecutar_menu_categorias():
    while True:
        menu_categorias()

        try:
            opcion = int(input("\nSelecciona una opcion: "))
        except ValueError:
            print("Debes ingresar un número válido")
            continue

        if opcion == 0:
            print("VOlviendo al menú principal...")
            break

        elif opcion == 1:
            print("\n--- CREAR CATEGORIA ---")
            nombre = input("Nombre: ")
            descripcion = input("Descripción: ")

            try:
                 crear_categoria_service(nombre, descripcion)
                 print("Categoria registrada correctamente")
            except ValueError as error:
                print(f"Error: {error}")
            except Exception as error:
                print(f"Error: {error}")

        elif opcion == 2:
            print("Seleccionaste listar categorias")
            break

        elif opcion == 3:
            print("Seleccionaste buscar categoria")
            break

        elif opcion == 4:
            print("Seleccionaste actualizar categoria")
            break

        elif opcion == 5:
            print("Seleccionaste desactivar categoria")
            break

        else:
            print("Opción invalida")