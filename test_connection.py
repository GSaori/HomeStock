from database.connection import conectar

try:
    connection = conectar()

    print("¡Conexión exitosa!")

    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), current_user, version();")
        result = cursor.fetchone()

        print("Base de datos:", result[0])

    connection.close()

except Exception as error:
    print("Error de conexión:", error)