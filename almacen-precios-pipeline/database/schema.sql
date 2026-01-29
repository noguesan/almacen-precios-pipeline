CREATE TABLE productos (
    id_producto SERIAL PRIMARY KEY,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    marca TEXT NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(nombre, marca)
);

CREATE TABLE cargas (
    id_carga SERIAL PRIMARY KEY,
    fecha_carga TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    archivo_origen TEXT,
    total_registros INT,
    registros_insertados INT,
    registros_error INT
);

CREATE TABLE precios (
    id_precio SERIAL PRIMARY KEY,
    id_producto INT REFERENCES productos(id_producto),
    precio NUMERIC NOT NULL,
    fecha_precio DATE NOT NULL,
    id_carga INT REFERENCES cargas(id_carga)
);
