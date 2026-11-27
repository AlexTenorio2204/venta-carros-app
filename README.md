# Proyecto Django Individual — Venta de Vehículos (`venta-carros-app`)

Aplicación web desarrollada en **Django** para la gestión de inventario y venta de vehículos de una concesionaria, siguiendo la arquitectura modular por paquetes (`models/`, `forms/`, `views/`, `urls/`) y control de acceso basado en grupos y permisos.

## Modelo de Datos (4 Entidades)

1. **`Marca`**: Fabricante del vehículo (`nombre`, `pais_origen`, `sitio_web`, `creado_por`).
2. **`Caracteristica`**: Equipamiento opcional (`nombre`, `categoria` con `TextChoices`, `descripcion`, `creado_por`).
3. **`Vehiculo`**: Unidad en inventario (`marca` FK con `related_name="vehiculos"`, `modelo`, `anio`, `precio` `DecimalField`, `estado` con `TextChoices`, `fecha_ingreso`, `caracteristicas` `ManyToManyField`, `creado_por`).
4. **`Venta`**: Operación comercial (`vehiculo` FK con `related_name="ventas"`, `cliente_nombre`, `cliente_email`, `metodo_pago` con `TextChoices`, `fecha_venta`, `monto_final` `DecimalField`, `creado_por`).

## Cómo levantar el proyecto desde cero (Windows)

1. Extraer la carpeta `venta-carros-app` y abrir una terminal dentro de ella (o hacer doble clic en `iniciar_windows.bat`).
2. Crear y activar el entorno virtual:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Instalar dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
4. Aplicar migraciones:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Cargar grupos, permisos, usuarios y datos de prueba:
   ```powershell
   python manage.py cargar_datos_iniciales
   ```
6. Iniciar el servidor de desarrollo:
   ```powershell
   python manage.py runserver
   ```
   Abrir `http://127.0.0.1:8000/` en el navegador.

## Usuarios de Prueba

| Usuario | Contraseña | Grupo / Rol | Permisos principales |
| :--- | :--- | :--- | :--- |
| `admin` | `Admin1234*` | Superusuario | Acceso total al sistema y `/admin/` |
| `gestor_admin` | `Gestor1234*` | `administradores` | Crear, editar y eliminar en las 4 tablas |
| `asesor_ana` | `Asesor1234*` | `consultores` | Ver todo; crear vehículos y ventas; editar/eliminar solo los vehículos creados por ella |
| `asesor_luis` | `Asesor1234*` | `consultores` | Ver todo; crear vehículos y ventas; editar/eliminar solo los vehículos creados por él |

# AutoVentas Django (venta-carros-app)

Aplicacion web desarrollada en Django para la gestion de un catalogo de vehiculos, marcas, caracteristicas y ventas, con control de acceso por roles (administradores y consultores), carga inicial de datos y flujo CRUD modular.

El sistema permite consultar el inventario, filtrar registros por estado (Disponible, Vendido, etc.), administrar las cuatro entidades principales (Marca, Caracteristica, Vehiculo y Venta) y aplicar restricciones segun el rol y la propiedad del registro.

El proyecto sigue una arquitectura modular en Windows con config para la configuracion general de Django y vehiculos para la aplicacion del dominio, incluyendo migrations, management, static/vehiculos, templates/vehiculos, urls, views, admin.py, forms.py, models.py y tests.py.

En el modelo de datos, Marca agrupa las marcas fabricantes, Caracteristica representa atributos asociados a los vehiculos, Vehiculo centraliza el catalogo y Venta registra las operaciones de venta vinculadas a los vehiculos, con formularios ModelForm, validaciones clean_* y grupos administradores y consultores.

Para instalar y ejecutar el proyecto localmente en Windows con PowerShell dentro de la carpeta del proyecto, crea y activa el entorno virtual venv, instala dependencias y aplica migraciones y datos iniciales:

python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py cargar_datos_iniciales
python manage.py runserver

Con el servidor activo puedes acceder a http://127.0.0.1:8000/ o http://127.0.0.1:8000/vehiculos/ para el catalogo y http://127.0.0.1:8000/admin/ para la administracion, manteniendo excluidos en .gitignore archivos locales como venv, __pycache__ y db.sqlite3 mientras conservas vehiculos/migrations.

Sube tus commits descriptivos al repositorio remoto https://github.com/AlexTenorio2204/venta-carros-app.git mediante git add ., git commit -m "Mensaje descriptivo" y git push -u origin main.
