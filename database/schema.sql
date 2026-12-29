
-- =====================================
-- HOMESTOCK CLI
-- Database schema - MVP 1.0
-- =====================================

-- 1. CATEGORIAS
CREATE TABLE categorias (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion TEXT,
    activa BOOLEAN NOT NULL DEFAULT TRUE
);

-- 2. PRODUCTOS
CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    categoria_id INTEGER NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    unidad_medida VARCHAR(30) NOT NULL,
    stock_actual NUMERIC(10,2) NOT NULL DEFAULT 0,
    stock_minimo NUMERIC(10,2) NOT NULL DEFAULT 0,
    activo BOOLEAN NOT NULL DEFAULT TRUE,

    CONSTRAINT fk_producto_categoria
        FOREIGN KEY (categoria_id)
        REFERENCES categorias(id),

    CONSTRAINT chk_stock_actual
        CHECK (stock_actual >= 0),

    CONSTRAINT chk_stock_minimo
        CHECK (stock_minimo >= 0)
);

-- 3. MOVIMIENTOS
CREATE TABLE movimientos (
    id SERIAL PRIMARY KEY,
    producto_id INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    cantidad NUMERIC(10,2) NOT NULL,
    fecha TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    observaciones TEXT,

    CONSTRAINT fk_movimiento_producto
        FOREIGN KEY (producto_id)
        REFERENCES productos(id),

    CONSTRAINT chk_tipo_movimiento
        CHECK (tipo IN ('ENTRADA', 'CONSUMO', 'AJUSTE')),

    CONSTRAINT chk_cantidad_movimiento
        CHECK (cantidad > 0)
);

-- INDICES
CREATE INDEX idx_productos_categoria
    ON productos(categoria_id);

CREATE INDEX idx_movimientos_producto
    ON movimientos(producto_id);

CREATE INDEX idx_movimientos_fecha
    ON movimientos(fecha);
