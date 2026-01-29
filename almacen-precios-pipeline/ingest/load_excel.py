# Importa pandas para leer el archivo Excel y manipular datos en forma de tabla
import pandas as pd

# Importa psycopg2 para conectarse a PostgreSQL desde Python
import psycopg2

# Importa módulos para trabajar con archivos y carpetas
import os
import shutil

# Importa datetime para generar la fecha del nombre del archivo procesado
from datetime import datetime

# ---------------------------
# DEFINIR CARPETAS DEL PIPELINE
# ---------------------------

# Carpeta donde el usuario coloca archivos nuevos
INPUT_FOLDER = "cargar_datos/datos_a_cargar"

# Carpeta donde se moverán archivos ya procesados
PROCESSED_FOLDER = "cargar_datos/datos_procesados"

# ---------------------------
# CONEXIÓN A LA BASE DE DATOS
# ---------------------------

# Crear conexión a PostgreSQL
conn = psycopg2.connect(
    dbname="almacen_db",         # Nombre de la base de datos
    user="almacen_user",         # Usuario
    password="almacen_pass",     # Contraseña
    host="localhost",            # Dirección del servidor
    port="5432"                  # Puerto PostgreSQL
)

# Crear cursor para ejecutar SQL
cursor = conn.cursor()

# ---------------------------
# BUSCAR ARCHIVOS EXCEL PARA CARGAR
# ---------------------------

# Lista archivos .xlsx dentro de la carpeta de entrada
files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(".xlsx")]

# Si no hay archivos, se cancela el proceso
if not files:
    print("No hay archivos para cargar en la carpeta datos_a_cargar.")
    exit()

# Tomar el primer archivo disponible
file_name = files[0]
file_path = os.path.join(INPUT_FOLDER, file_name)

print(f"Procesando archivo: {file_name}")

# ---------------------------
# LEER ARCHIVO EXCEL
# ---------------------------

# Leer el Excel en un DataFrame (tabla en memoria)
df = pd.read_excel(file_path)

# ---------------------------
# REGISTRAR LA CARGA EN LA TABLA "cargas"
# ---------------------------

# Insertar metadata del proceso en la tabla cargas
cursor.execute("""
    INSERT INTO cargas (archivo_origen, total_registros)
    VALUES (%s, %s)
    RETURNING id_carga
""", (file_name, len(df)))

# Obtener el ID de la carga generada
id_carga = cursor.fetchone()[0]

# Contadores para métricas de calidad
insertados = 0
errores = 0

# ---------------------------
# PROCESAR CADA FILA DEL EXCEL
# ---------------------------

# Recorrer fila por fila
for _, row in df.iterrows():
    try:
        # ---------------------------
        # INSERTAR PRODUCTO SI NO EXISTE
        # ---------------------------

        # Inserta el producto solo si no existe (según nombre + marca)
        cursor.execute("""
            INSERT INTO productos (nombre, categoria, marca)
            VALUES (%s, %s, %s)
            ON CONFLICT (nombre, marca) DO NOTHING
        """, (
            row["producto"],   # Nombre del producto
            row["categoria"],  # Categoría
            row["marca"]       # Marca
        ))

        # ---------------------------
        # OBTENER EL ID DEL PRODUCTO
        # ---------------------------

        # Busca el ID asignado por la base de datos
        cursor.execute("""
            SELECT id_producto FROM productos
            WHERE nombre = %s AND marca = %s
        """, (
            row["producto"],
            row["marca"]
        ))

        id_producto = cursor.fetchone()[0]

        # ---------------------------
        # INSERTAR PRECIO EN HISTORIAL
        # ---------------------------

        # Guarda el precio con fecha y referencia a la carga
        cursor.execute("""
            INSERT INTO precios (id_producto, precio, fecha_precio, id_carga)
            VALUES (%s, %s, %s, %s)
        """, (
            id_producto,                    # Relación al producto
            row["precio"],                  # Precio
            row["fecha_actualizacion"],    # Fecha del Excel
            id_carga                        # Relación a la carga
        ))

        # Incrementa contador de inserciones exitosas
        insertados += 1

    except Exception as e:
        # Si falla una fila, se registra el error y continúa
        print("Error en fila:", row.to_dict(), "| Error:", e)
        errores += 1

# ---------------------------
# ACTUALIZAR RESULTADO DE LA CARGA
# ---------------------------

# Guarda métricas finales de la carga
cursor.execute("""
    UPDATE cargas
    SET registros_insertados = %s,
        registros_error = %s
    WHERE id_carga = %s
""", (insertados, errores, id_carga))

# Confirmar cambios en la base de datos
conn.commit()

# ---------------------------
# MOVER ARCHIVO A DATOS PROCESADOS
# ---------------------------

# Generar fecha actual para el nombre
fecha = datetime.now().strftime("%Y-%m-%d")

# Base del nombre nuevo del archivo
base_name = f"datos_procesados_{fecha}"

# Generar índice incremental para evitar sobrescribir
index = 1
while True:
    new_name = f"{index}-{base_name}.xlsx"
    new_path = os.path.join(PROCESSED_FOLDER, new_name)

    # Si el nombre no existe, se usa
    if not os.path.exists(new_path):
        break

    index += 1

# Mover archivo original a carpeta de procesados
shutil.move(file_path, new_path)

# ---------------------------
# CIERRE DEL PROCESO
# ---------------------------

# Cerrar cursor y conexión
cursor.close()
conn.close()

# Mensajes finales
print("Carga finalizada correctamente")
print(f"Filas insertadas: {insertados}")
print(f"Filas con error: {errores}")
print(f"Archivo movido a: {new_path}")