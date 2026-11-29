# 🐾 VetCare – Sistema Web de Gestión Veterinaria

## 📌 Descripción del proyecto

**VetCare** es un sistema web desarrollado para apoyar la administración y gestión de una clínica veterinaria. Su propósito es organizar la información de clientes, mascotas, veterinarios, citas médicas, historiales clínicos, vacunas, pagos y usuarios, facilitando el acceso, registro y control de los datos.

El sistema fue desarrollado como proyecto académico de la carrera de Ingeniería de Sistemas de la Universidad Pública de El Alto (UPEA), utilizando Python y el framework Flask.

## 🎯 Objetivo del proyecto

Desarrollar un sistema web que permita administrar de manera organizada la información y los principales procesos de una clínica veterinaria, mejorando el registro, consulta y seguimiento de los servicios ofrecidos.

## ⚙️ Funcionalidades principales

El sistema cuenta con los siguientes módulos:

- **Autenticación:** inicio y cierre de sesión y control de acceso.
- **Administración:** panel administrativo con indicadores y estadísticas.
- **Usuarios:** registro, consulta, edición y administración de cuentas.
- **Clientes:** registro y administración de los datos de los propietarios.
- **Mascotas:** gestión de información de las mascotas.
- **Veterinarios:** administración de los datos de los profesionales.
- **Citas:** programación y seguimiento de citas veterinarias.
- **Historiales clínicos:** registro y consulta de información médica.
- **Vacunas:** administración de los registros de vacunación.
- **Pagos:** gestión de los pagos correspondientes a los servicios veterinarios.

## 🛠️ Tecnologías utilizadas

| Tecnología | Descripción |
|---|---|
| Python 3.12 | Lenguaje de programación |
| Flask | Framework web |
| SQLite | Base de datos para desarrollo local |
| PostgreSQL | Base de datos para entornos de producción |
| SQLAlchemy | ORM para la interacción con la base de datos |
| Flask-SQLAlchemy | Integración de SQLAlchemy con Flask |
| Flask-Migrate | Administración de migraciones |
| Alembic | Control de versiones del esquema de base de datos |
| Flask-Login | Autenticación y sesiones |
| Flask-Bcrypt | Protección de contraseñas |
| Flask-WTF | Formularios y protección CSRF |
| WTForms | Validación y manejo de formularios |
| Bootstrap 5 | Diseño de interfaces |
| HTML, CSS y JavaScript | Desarrollo de las interfaces |
| Chart.js | Visualización de estadísticas |
| Pytest | Pruebas automatizadas |
| Gunicorn | Servidor de aplicaciones para producción |

## 📂 Estructura del proyecto

La aplicación utiliza una arquitectura modular basada en Flask y el patrón Application Factory.

```text
VETCARE/
│
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── config_loader.py
│   │
│   ├── blueprints/
│   │   ├── admin/
│   │   ├── auth/
│   │   ├── citas/
│   │   ├── clientes/
│   │   ├── historiales/
│   │   ├── main/
│   │   ├── mascotas/
│   │   ├── pagos/
│   │   ├── usuarios/
│   │   ├── vacunas/
│   │   └── veterinarios/
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── cita.py
│   │   ├── cliente.py
│   │   ├── historial.py
│   │   ├── mascota.py
│   │   ├── pago.py
│   │   ├── usuario.py
│   │   ├── vacuna.py
│   │   └── veterinario.py
│   │
│   ├── static/
│   │   ├── img/
│   │   ├── css/
│   │   │   └── styles.css
│   │   └── js/
│   │       ├── charts.js
│   │       └── main.js
│   │
│   ├── templates/
│   │   ├── admin/
│   │   ├── auth/
│   │   ├── citas/
│   │   ├── clientes/
│   │   ├── historiales/
│   │   ├── main/
│   │   ├── mascotas/
│   │   ├── pagos/
│   │   ├── usuarios/
│   │   ├── vacunas/
│   │   └── veterinarios/
│   │
│   └── utils/
│       ├── decorators.py
│       └── seed.py
│
├── migrations/
│   ├── versions/
│   ├── alembic.ini
│   ├── env.py
│   └── script.py.mako
│
├── tests/
│
├── config.py
├── run.py
├── requirements.txt
├── pytest.ini
├── migrar_sqlite_postgres.py
├── .env.example
├── .gitignore
└── README.md
```

**Nota:** Los directorios `instance/` y `venv/`, así como el archivo `.env`, se mantienen fuera del repositorio porque contienen información local o privada.

---

# 💻 Requisitos previos

Para instalar y ejecutar el proyecto se necesita:

- Python 3.12 o una versión compatible.
- pip.
- Git.
- Un navegador web actualizado.

Para utilizar PostgreSQL también se necesita:

- PostgreSQL.
- pgAdmin 4 (opcional, recomendado para administrar visualmente la base de datos).

# 🚀 Instalación y ejecución local

Esta sección describe el procedimiento para instalar VetCare desde GitHub y ejecutarlo inicialmente con SQLite.

## 1. Clonar el repositorio

Abrir Git Bash y ejecutar:

```bash
git clone https://github.com/BrayanApaza2002/Repositorio-vetcare.git
```

## 2. Ingresar al directorio del proyecto

```bash
cd Repositorio-vetcare
```

## 3. Crear el entorno virtual

```bash
python -m venv venv
```

## 4. Activar el entorno virtual

En Git Bash:

```bash
source venv/Scripts/activate
```

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Cuando el entorno esté activado, aparecerá `(venv)` al inicio de la línea de comandos.

## 5. Actualizar pip e instalar las dependencias

```bash
python -m pip install --upgrade pip
```

Instalar las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

## 6. Configurar las variables de entorno

Crear el archivo `.env` utilizando como referencia `.env.example`.

En Git Bash:

```bash
cp .env.example .env
```

En Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Abrir el archivo `.env` y configurar las variables necesarias para el entorno local.

Ejemplo:

```env
FLASK_CONFIG=development
SECRET_KEY=replace-with-a-long-random-secret
```

Para el desarrollo local se utiliza SQLite, según la configuración establecida en el proyecto.

**Importante:**

- Configurar una clave secreta propia.
- No publicar el archivo `.env`.
- No compartir contraseñas ni credenciales.
- El archivo `.env.example` debe contener únicamente valores de ejemplo.

## 7. Preparar la base de datos

Ejecutar las migraciones para crear las tablas de la base de datos:

```bash
flask --app run.py db upgrade
```

Comprobar la revisión aplicada:

```bash
flask --app run.py db current
```

Consultar las migraciones disponibles:

```bash
flask --app run.py db heads
```

Las migraciones permiten crear y actualizar la estructura de la base de datos sin tener que construir manualmente las tablas.

## 8. Crear la cuenta inicial de administrador

Ejecutar el siguiente comando:

```bash
python -m app.utils.seed
```

El programa solicitará los datos necesarios para registrar la cuenta administrativa:

- Nombre.
- Apellido.
- Correo electrónico.
- Contraseña.
- Repetición de contraseña.

Esta cuenta permitirá ingresar al panel administrativo de VetCare.

Los demás usuarios podrán administrarse desde el módulo correspondiente del sistema.

## 9. Iniciar la aplicación

Ejecutar:

```bash
python run.py
```

Abrir el navegador y acceder a:

```text
http://127.0.0.1:5000
```

Ingresar con el correo y la contraseña de la cuenta de administrador creada anteriormente.

---

# 🗄️ Base de datos

VetCare utiliza dos alternativas de almacenamiento según el entorno:

- **Desarrollo local:** SQLite.
- **Producción:** PostgreSQL.

La base de datos contempla las siguientes tablas principales:

1. `usuarios`
2. `clientes`
3. `veterinarios`
4. `mascotas`
5. `citas`
6. `historiales`
7. `vacunas`
8. `pagos`

También utiliza `alembic_version` para controlar las versiones de las migraciones.

## Relaciones entre las tablas

Las tablas se encuentran relacionadas mediante claves primarias y foráneas para mantener la integridad de los datos.

- Las mascotas se relacionan con los clientes.
- Las citas se relacionan con clientes, mascotas y veterinarios.
- Los historiales clínicos se relacionan con mascotas y veterinarios.
- Las vacunas se relacionan con mascotas y veterinarios.
- Los pagos se relacionan con clientes y pueden relacionarse con citas o vacunas.

---

# 🐘 Configuración de PostgreSQL

Esta sección explica cómo configurar PostgreSQL localmente utilizando pgAdmin 4.

## 1. Instalar PostgreSQL y pgAdmin 4

Instalar PostgreSQL y pgAdmin 4 en Windows.

Una vez instalados, abrir pgAdmin 4 y conectarse al servidor PostgreSQL.

## 2. Crear la base de datos VetCare

En pgAdmin 4:

1. Desplegar el servidor PostgreSQL.
2. Ingresar a `Databases`.
3. Hacer clic derecho sobre `Databases`.
4. Seleccionar `Create → Database`.
5. Escribir el nombre `vetcare`.
6. Seleccionar el propietario correspondiente.
7. Guardar los cambios.

La base de datos se utilizará para almacenar la información de VetCare en PostgreSQL.

## 3. Instalar el controlador de PostgreSQL

Con el entorno virtual activado, ejecutar:

```bash
pip install "psycopg[binary]"
```

Este controlador permite que SQLAlchemy se comunique con PostgreSQL.

## 4. Configurar la conexión en el archivo .env

Abrir el archivo `.env` y configurar:

```env
FLASK_CONFIG=production
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_URL=postgresql+psycopg://USUARIO:CONTRASEÑA@localhost:5432/vetcare
```

Reemplazar:

- `USUARIO`: usuario de PostgreSQL.
- `CONTRASEÑA`: contraseña correspondiente.
- `localhost`: dirección del servidor PostgreSQL.
- `5432`: puerto de PostgreSQL.
- `vetcare`: nombre de la base de datos.

No utilizar literalmente los valores de ejemplo. Se deben introducir las credenciales configuradas en el servidor.

**Importante:** Esta configuración es para PostgreSQL local. Para utilizar Render se necesita una dirección de conexión de PostgreSQL accesible desde el servicio desplegado.

## 5. Comprobar la conexión

Con el entorno virtual activado, ejecutar:

```bash
python -c "from app import create_app; from app.extensions import db; app=create_app(); app.app_context().push(); print(db.engine.connect().exec_driver_sql('SELECT current_database(), current_user').fetchone())"
```

Si la conexión es correcta, se mostrará el nombre de la base de datos y el usuario conectado.

## 6. Ejecutar las migraciones en PostgreSQL

Una vez configurada la conexión, ejecutar:

```bash
flask --app run.py db current
```

Consultar las migraciones disponibles:

```bash
flask --app run.py db heads
```

Aplicar las migraciones:

```bash
flask --app run.py db upgrade
```

Con esto se crean las tablas y relaciones definidas en las migraciones del proyecto.

---

# 🔄 Migración de datos desde SQLite hacia PostgreSQL

VetCare incorpora el script `migrar_sqlite_postgres.py`, utilizado para transferir los registros existentes desde la base de datos SQLite hacia PostgreSQL.

**Este procedimiento está destinado a instalaciones que ya tienen información registrada en SQLite. No es necesario ejecutarlo cuando se instala VetCare desde cero.**

## 1. Realizar una copia de seguridad

Antes de transferir información, realizar una copia de seguridad del archivo SQLite original.

El archivo de base de datos utilizado en el entorno local se encuentra en:

```text
instance/vetcare.db
```

Conservar esta copia hasta verificar que los datos se hayan transferido correctamente y que el sistema funcione en PostgreSQL.

## 2. Configurar PostgreSQL

Comprobar que:

- PostgreSQL esté iniciado.
- La base de datos `vetcare` exista.
- El archivo `.env` tenga la conexión correcta.
- El entorno virtual esté activado.
- El controlador Psycopg esté instalado.

## 3. Crear la estructura de la base de datos PostgreSQL

Ejecutar:

```bash
flask --app run.py db upgrade
```

Esto aplica las migraciones disponibles y prepara las tablas de destino.

## 4. Ejecutar el script de transferencia

Desde la carpeta principal del proyecto, ejecutar:

```bash
python migrar_sqlite_postgres.py
```

El script realiza las siguientes operaciones:

1. Lee los registros de la base de datos SQLite.
2. Comprueba la estructura de las tablas.
3. Transfiere los registros hacia PostgreSQL.
4. Respeta el orden de las relaciones entre las tablas.
5. Ajusta las secuencias de identificadores de PostgreSQL.
6. Utiliza una transacción para proteger la operación de transferencia.

El script no debe ejecutarse repetidamente sobre una base de destino que ya contiene registros. Primero se debe verificar el estado de la transferencia para evitar duplicaciones o errores.

## 5. Verificar los registros transferidos

Desde pgAdmin 4:

1. Ingresar a la base de datos `vetcare`.
2. Abrir `Tools → Query Tool`.
3. Ejecutar la siguiente consulta:

```sql
SELECT 'usuarios' AS tabla, COUNT(*) AS registros FROM usuarios
UNION ALL
SELECT 'clientes', COUNT(*) FROM clientes
UNION ALL
SELECT 'mascotas', COUNT(*) FROM mascotas
UNION ALL
SELECT 'veterinarios', COUNT(*) FROM veterinarios
UNION ALL
SELECT 'citas', COUNT(*) FROM citas
UNION ALL
SELECT 'historiales', COUNT(*) FROM historiales
UNION ALL
SELECT 'vacunas', COUNT(*) FROM vacunas
UNION ALL
SELECT 'pagos', COUNT(*) FROM pagos;
```

Comparar los resultados con los registros de la base de datos SQLite original.

### Resultado de la transferencia realizada

En la migración realizada durante el desarrollo de VetCare se transfirieron correctamente los siguientes registros:

| Tabla | Registros transferidos |
|---|---:|
| usuarios | 7 |
| clientes | 4 |
| mascotas | 5 |
| veterinarios | 5 |
| citas | 5 |
| historiales | 5 |
| vacunas | 5 |
| pagos | 6 |
| **Total** | **42** |

La transferencia se realizó respetando las relaciones entre las tablas y conservando los identificadores de los registros.

## 6. Comprobar la versión de las migraciones

Ejecutar:

```bash
flask --app run.py db current
```

La revisión aplicada debe coincidir con la última migración disponible:

```bash
flask --app run.py db heads
```

## 7. Ejecutar VetCare con PostgreSQL

Iniciar el proyecto:

```bash
python run.py
```

Abrir:

```text
http://127.0.0.1:5000
```

Comprobar el inicio de sesión y el funcionamiento de los módulos del sistema.

**Recomendación:** No eliminar la base de datos SQLite ni sus copias de seguridad hasta completar las pruebas de funcionamiento con PostgreSQL.

---

# 🔐 Seguridad

El sistema incorpora mecanismos básicos de seguridad:

- Autenticación mediante inicio de sesión.
- Gestión de sesiones con Flask-Login.
- Protección de contraseñas mediante hash con Flask-Bcrypt.
- Protección CSRF mediante Flask-WTF.
- Control de acceso basado en roles.
- Configuración mediante variables de entorno.
- Separación de la configuración de desarrollo y producción.

Los archivos `.env`, las bases de datos locales y las copias de seguridad no deben publicarse en GitHub.

# 🧪 Pruebas automatizadas

El proyecto utiliza Pytest para comprobar el funcionamiento de sus módulos.

Para ejecutar las pruebas:

```bash
python -m pytest -v
```

Las pruebas permiten verificar diferentes funcionalidades y detectar posibles errores durante el desarrollo.

---

# ☁️ Despliegue en Render

El proyecto puede desplegarse como un servicio web en Render utilizando PostgreSQL como base de datos.

## 1. Preparar el repositorio

El código fuente debe encontrarse publicado en GitHub.

Repositorio:

https://github.com/BrayanApaza2002/Repositorio-vetcare

## 2. Crear el servicio web

En Render:

1. Crear una cuenta o iniciar sesión.
2. Seleccionar `New → Web Service`.
3. Conectar el repositorio de GitHub.
4. Seleccionar el proyecto VetCare.
5. Configurar los comandos de construcción e inicio.

## 3. Configuración del servicio

| Parámetro | Valor |
|---|---|
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn run:app` |

## 4. Configurar PostgreSQL

Crear una base de datos PostgreSQL en un proveedor accesible desde Render.

Configurar las variables de entorno del servicio:

| Variable | Descripción |
|---|---|
| `FLASK_CONFIG` | `production` |
| `SECRET_KEY` | Clave secreta segura |
| `DATABASE_URL` | Dirección de conexión de PostgreSQL |

La dirección de conexión debe corresponder a la base de datos configurada para el servicio.

## 5. Aplicar las migraciones en producción

Antes de utilizar la aplicación, ejecutar las migraciones sobre la base de datos de producción:

```bash
flask --app run.py db upgrade
```

**Importante:** La base de datos SQLite local no se publica ni se transfiere automáticamente al entorno de producción. La transferencia de registros debe realizarse mediante un procedimiento controlado cuando sea necesaria.

---

# 📤 Control de versiones con Git y GitHub

Para mantener actualizado el repositorio de VetCare se utilizan los siguientes comandos desde Git Bash.

## 1. Ingresar a la carpeta del proyecto

```bash
cd /c/VETCARE
```

## 2. Activar el entorno virtual

```bash
source venv/Scripts/activate
```

## 3. Consultar el estado del repositorio

```bash
git status
```

## 4. Descargar información del repositorio remoto

```bash
git fetch origin
```

## 5. Integrar cambios remotos

Si existen cambios nuevos en GitHub, integrarlos mediante:

```bash
git pull --rebase origin main
```

Este comando permite incorporar los cambios remotos antes de publicar los commits locales.

## 6. Agregar los archivos modificados

Para agregar todos los archivos que no estén excluidos por `.gitignore`:

```bash
git add .
```

También se pueden agregar archivos específicos:

```bash
git add migrar_sqlite_postgres.py
```

## 7. Crear un commit

```bash
git commit -m "Descripción de los cambios realizados"
```

## 8. Subir los cambios a GitHub

```bash
git push origin main
```

## 9. Verificar la sincronización

```bash
git status
```

El resultado esperado es:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Importante:** No utilizar `git push --force` como método habitual para sincronizar el proyecto, ya que puede sobrescribir el historial remoto.

---

# 👨‍💻 Autores

**Brayan Apaza Alcon**

**Jose Apaza Choque**

**Fabiola Ingrid Mollinedo García**

- Carrera: Ingeniería de Sistemas.
- Universidad: Universidad Pública de El Alto (UPEA).
- Asignatura: Tecnologías Emergentes II.
- Semestre: Séptimo semestre, paralelo C.
- Gestión: 2026.

# 📚 Propósito académico

Este proyecto fue desarrollado con fines académicos como parte de las actividades de la asignatura Tecnologías Emergentes II. Su desarrollo permitió aplicar conocimientos de programación web, diseño de bases de datos, arquitectura modular, autenticación, seguridad, migraciones y pruebas de software.

El sistema busca proporcionar una herramienta que facilite la administración de los procesos de una clínica veterinaria mediante una aplicación web organizada y modular.
