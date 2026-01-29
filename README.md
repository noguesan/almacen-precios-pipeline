🛒 Sistema Simple de Carga y Publicación de Precios de un Almacén
📌 Descripción general

Este proyecto implementa un sistema simple para cargar, procesar, almacenar y publicar listas de precios de un almacén, utilizando archivos Excel como fuente de datos.

El sistema automatiza la limpieza, validación y persistencia de la información en una base de datos PostgreSQL, expone los precios mediante una API REST, y permite su consulta desde una página web pública simple.

El objetivo principal es aprender y demostrar buenas prácticas en ingeniería de datos, bases de datos y desarrollo backend, sirviendo además como proyecto de portfolio profesional.

🎯 Objetivo del proyecto

Desarrollar un sistema que permita:

📥 Cargar listas de precios desde archivos Excel

🧹 Limpiar y validar datos automáticamente

🗄️ Almacenar precios en una base de datos relacional

🕒 Mantener historial de precios

🌐 Publicar precios mediante una API REST

🖥️ Visualizar productos en una web simple

🐳 Ejecutar todo el sistema en un entorno replicable con Docker

📐 Alcance del proyecto
✅ Incluye

Carga de datos desde archivos Excel

Limpieza y validación básica de datos

Inserción eficiente en PostgreSQL

Registro histórico de precios

API REST para consulta de productos y precios

Página web simple para visualización

Automatización básica del proceso de carga

Contenedorización con Docker y Docker Compose

Documentación técnica del sistema

❌ No incluye (para mantenerlo simple)

Autenticación de usuarios

Sistema de pagos

Panel administrativo avanzado

Machine Learning o predicción de precios

Integraciones externas complejas

Infraestructura cloud paga

🧱 Arquitectura general
Archivo Excel
      ↓
Scripts de carga (Python)
      ↓
Limpieza y validación de datos
      ↓
Base de Datos PostgreSQL
      ↓
API REST (FastAPI)
      ↓
Web pública simple (HTML / JS)
      ↓
Docker / Docker Compose (entorno replicable)

📁 Estructura del proyecto
almacen-precios-pipeline/
│
├── cargar_datos/        # Scripts para carga de archivos Excel
├── database/            # Scripts de creación y gestión de la BD
├── docker/              # Configuración de contenedores
├── ingest/              # Procesamiento, limpieza y validación de datos
├── docker-compose.yml   # Orquestación de servicios
│
├── guia_de_proyecto/    # Documentación adicional
└── README.md            # Documentación principal

🛠️ Stack tecnológico
Lenguaje principal

Python

Procesamiento de datos

pandas

openpyxl

Base de datos

PostgreSQL

Backend / API

FastAPI

Frontend (web pública)

HTML

CSS

JavaScript

Automatización

Scripts Python

Ejecución manual o programable

Contenedores

Docker

Docker Compose

Control de versiones

Git

GitHub

🚀 Cómo ejecutar el proyecto
1️⃣ Clonar el repositorio
git clone https://github.com/tu_usuario/almacen-precios-pipeline.git
cd almacen-precios-pipeline

2️⃣ Levantar los servicios con Docker
docker-compose up --build

3️⃣ Cargar datos

Colocar archivos Excel en la carpeta correspondiente y ejecutar el script de carga:

python cargar_datos/cargar_excel.py

4️⃣ Consultar la API

Ejemplo de endpoint:

GET http://localhost:8000/precios

5️⃣ Ver la web pública

Abrir en el navegador:

http://localhost:3000

🧠 Qué demuestra este proyecto

Este proyecto evidencia conocimientos en:

🗄️ Modelado de bases de datos relacionales

🔄 Automatización de cargas de datos

🧹 Limpieza y validación de información

🧩 Desarrollo de APIs REST

🔗 Integración backend – base de datos

🐳 Deploy con Docker

📝 Documentación técnica profesional

⚙️ Buenas prácticas de ingeniería de datos

📌 Posibles mejoras futuras

Autenticación de usuarios

Panel administrativo

Dashboard de visualización

Programación automática de cargas

Integración con fuentes de datos externas

Despliegue en la nube