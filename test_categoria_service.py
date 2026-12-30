from services.categoria_service import crear_categoria_service

try:
    resultado = crear_categoria_service(
        "Limpieza",
        "Productos para limpiar el hogar"
    )

    print("Categoría registrada correctamente")

except ValueError as error:
    print("Error de validación:", error)

except Exception as error:
    print("Error:", error)
