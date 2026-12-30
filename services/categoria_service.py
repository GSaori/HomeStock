import psycopg
from repositories.categoria_repository import(crear_categoria, obtener_categorias, obtener_categorias_por_id, actualizar_categoria, desactivar_categoria)

def validar_nombre(nombre):
    if not nombre or not nombre.strip():
        raise ValueError("El nombre de la categoria es obligatorio")

def crear_categoria_service(nombre, descripcion):
    validar_nombre(nombre)

    nombre = nombre.strip()

    if descripcion:
        descripcion = descripcion.strip()

    try:
        return crear_categoria(nombre, descripcion)

    except psycopg.errors.UniqueViolation:
        raise ValueError("Ya existe una categoria con ese nombre")
    
def listar_categorias():
    return  obtener_categorias()

def buscar_categoria(categoria_id):
    if categoria_id <= 0:
        raise ValueError("El ID debe ser mayor que cero")

    return obtener_categorias_por_id(categoria_id)

def actualizar_categoria_service(categoria_id, nombre, descripcion):
    if categoria_id <= 0:
        raise ValueError("El ID debe ser mayor que cero")

    validar_nombre(nombre)
    
    nombre = nombre.strip()
    
    if descripcion:
        descripcion = descripcion.strip()

    return actualizar_categoria(categoria_id, nombre, descripcion)

def desactivar_categoria_service(categoria_id):
    if categoria_id <= 0:
        raise ValueError("El ID debe ser mayor que cero")

    return desactivar_categoria()