💰 Sistema de Gestión de Gastos Personales (Multimoneda)

Sistema modular desarrollado en Python orientado a la gestión eficiente de finanzas personales. Permite el control de transacciones económicas mediante autenticación de usuarios, categorización de gastos, filtrado dinámico y un módulo especializado en conversión y recálculo multimoneda.

🚀 Características Principales

Control de Acceso: Sistema de autenticación con registro y validación de credenciales por usuario.

Soporte Multidivisa: Registro de gastos operando en diferentes monedas (COP, USD, EUR).

Conversión y Normalización Automática: Módulo inteligente que procesa y estandariza los montos a una moneda base preconfigurada utilizando tasas de cambio actualizables.

Consultas y Filtrado Avanzado: Listado de transacciones segmentadas por categoría y rangos temporales (día, semana, mes).

Reportes Financieros: Generación de resúmenes consolidados y exportación de datos a ficheros de texto (reporte.txt).

Persistencia Local: Almacenamiento estructurado de la información mediante archivos JSON, garantizando la integridad y disponibilidad de los datos.


📂 Arquitectura del Proyecto

El proyecto está diseñado bajo una arquitectura modular para separar responsabilidades:



main.py            # Controlador principal de la aplicación y gestión de menús.

funciones.py       # Lógica de negocio (CRUD de gastos, filtros y autenticación).

 datos.py           # Capa de persistencia para la lectura y escritura de archivos JSON.

multimoneda.py     # Motor de conversión de divisas y cálculo de totales agregados.

gastos.json        # Almacenamiento local de las transacciones registradas.

 usuarios.json      # Almacenamiento local de credenciales de usuario.

 tasas_cambio.json  # Configuración de la moneda base y factores de conversión.

🛠️ Requisitos del Sistema
Python 3.8 o superior instalado en el sistema operativo.

⚙️ Guía de Instalación y Ejecución
Clonar el repositorio:

Bash
git clone [https://github.com/migueduran0223/proyecto-1-Miguel-Dur-n-y-David-Mancilla.git](https://github.com/migueduran0223/proyecto-1-Miguel-Dur-n-y-David-Mancilla.git)
cd proyecto-1-Miguel-Duran-y-David-Mancilla

Ejecutar la aplicación:

Inicia el flujo principal del programa desde la terminal:

Bash
python main.py

Uso del sistema:

Al iniciar, el sistema solicitará autenticación (puedes registrar un nuevo usuario o utilizar credenciales existentes como profesor / 12345 provistas en el entorno por defecto).

Selecciona las opciones del menú interactivo para registrar gastos, listar transacciones o generar reportes financieros.

👥 Autores
Desarrollado como parte del proyecto académico por:

Miguel Durán

David Mancilla
