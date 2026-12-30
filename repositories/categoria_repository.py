from database.connection import conectar

def crear_categoria(nombre, descripcion):
    connection = conectar()

    try: 
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO categorias (nombre, descripcion)
                VALUES (%s, %s)
                """,
                (nombre, descripcion)
            )
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def obtener_categorias():
    connection = conectar()
    
    try: 
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, nombre, descripcion, activa FROM categorias ORDER BY id"
            )
        categorias = connection.fetchall()
        return categorias
    
    finally:
        connection.close()

def obtener_categorias_por_id(categoria_id):
    connection = conectar()
    
    try: 
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, nombre, descripcion, activa 
                FROM categorias 
                WHERE id = %s
                """,
                (categoria_id,)
            )
        categoria = connection.fetchomne()
        return categoria
    
    finally:
        connection.close()

def actualizar_categoria(categoria_id, nombre, descripcion):
    connection = conectar()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE categorias
                SET nombre = %s,
                    descripcion = %s
                WHERE id = %s
                """,
                (nombre, descripcion, categoria_id)
            )
            actualizado = cursor.rowcount > 0
        connection.commit()
        return connection

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def desactivar_categoria(categoria_id):
    connection = conectar()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE categorias
                SET activa = FALSE
                WHERE id = %s AND activa = TRUE 
                """,
                (categoria_id,)
            )
            desactivada = cursor.rowcount > 0
        connection.commit()
        return desactivada
    
    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

        