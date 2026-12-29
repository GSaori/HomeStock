# HomeStock CLI

**Sistema de gestión de inventario doméstico desde la terminal.**

HomeStock es una aplicación desarrollada en Python que permite administrar los productos de un hogar, controlar existencias y registrar movimientos de inventario mediante una interfaz de línea de comandos (CLI).

El proyecto comienza como una aplicación de consola conectada directamente a PostgreSQL, sin utilizar frameworks web ni APIs.

## Objetivo

Desarrollar una herramienta sencilla para controlar los productos disponibles en casa, conocer sus cantidades y mantener un historial de entradas y consumos.

## Funcionalidades

### MVP 1.0

- [ ] Gestión de categorías (CRUD).
- [ ] Registro y administración de productos.
- [ ] Consulta del inventario.
- [ ] Búsqueda de productos.
- [ ] Registro de entradas.
- [ ] Registro de consumos.
- [ ] Historial de movimientos.
- [ ] Identificación de productos con stock bajo.

### Funcionalidades futuras

- [ ] Gestión de envases abiertos y cerrados.
- [ ] Control de cantidades parciales.
- [ ] Registro de fechas de caducidad.
- [ ] Alertas de reposición.
- [ ] Generación de listas de compras.

## Arquitectura

La aplicación utiliza una arquitectura por capas:

```text
Usuario
   |
   v
CLI (Interfaz de terminal)
   |
   v
Services (Reglas de negocio)
   |
   v
Repositories (Consultas SQL)
   |
   v
PostgreSQL (Base de datos)
```

## Estructura del proyecto

```text
homestock-cli/
│
├── database/
├── repositories/
├── services/
└── cli/
│
├── .env
├── .gitignore
└── README.md
```

*La estructura se actualizará conforme avance el desarrollo.*

## Requisitos

- Python 3.10 o superior.
- Docker y Docker Compose (si se utiliza Compose).
- PostgreSQL 17.
- pip y entornos virtuales de Python.

## Instalación

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd homestock-cli
```

### 2. Crear entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` en la raíz:

```env
DB_HOST=localhost
DB_PORT=5434
DB_NAME=homestock
DB_USER=postgres
DB_PASSWORD=tu_contraseña
```

No subir el archivo `.env` al repositorio.

### 5. Preparar la base de datos

Ejecutar el esquema SQL:

```bash
docker exec -i homestock_postgres psql -U postgres -d homestock < database/schema.sql
```

### 6. Ejecutar la aplicación

```bash
python main.py
```

## Modelo de datos

El MVP utiliza tres tablas principales:

- **categorias:** almacena las categorías de productos.
- **productos:** almacena la información y existencias de cada producto.
- **movimientos:** registra entradas, consumos y ajustes.

## Estado del proyecto

**Versión actual: 0.1.0 — Desarrollo inicial**

- [x] Configuración del entorno Python.
- [x] Configuración de PostgreSQL con Docker.
- [x] Conexión Python–PostgreSQL.
- [x] Creación del esquema inicial.
- [ ] CRUD de categorías.
- [ ] CRUD de productos.
- [ ] Gestión de inventario.
- [ ] Historial de movimientos.
- [ ] Pruebas del MVP.