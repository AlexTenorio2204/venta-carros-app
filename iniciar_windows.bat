@echo off
title Concesionaria Django - Instalacion y Arranque
echo ======================================================
echo   Iniciando Proyecto Django: Venta de Vehiculos
echo ======================================================

if not exist "venv\Scripts\python.exe" (
    echo [1/4] Creando entorno virtual...
    python -m venv venv
)

echo [2/4] Instalando dependencias...
venv\Scripts\pip install -r requirements.txt

echo [3/4] Aplicando migraciones y cargando datos iniciales...
venv\Scripts\python manage.py migrate
venv\Scripts\python manage.py cargar_datos_iniciales

echo [4/4] Levantando servidor en http://127.0.0.1:8000/
start http://127.0.0.1:8000/
venv\Scripts\python manage.py runserver
pause
