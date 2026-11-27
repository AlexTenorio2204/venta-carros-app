from datetime import date
from decimal import Decimal

from django.contrib.auth.models import Group, Permission, User
from django.core.management.base import BaseCommand

from vehiculos.models import Caracteristica, Marca, Vehiculo, Venta


class Command(BaseCommand):
    help = "Crea grupos con permisos, usuarios de prueba y al menos 5 registros por cada una de las 4 tablas."

    def handle(self, *args, **options):
        # 1. Grupos y permisos
        grupo_admin, _ = Group.objects.get_or_create(name="administradores")
        grupo_consultores, _ = Group.objects.get_or_create(name="consultores")

        permisos_app = Permission.objects.filter(content_type__app_label="vehiculos")
        grupo_admin.permissions.set(permisos_app)

        codigos_consultores = [
            "view_marca",
            "view_caracteristica",
            "view_vehiculo",
            "add_vehiculo",
            "change_vehiculo",
            "delete_vehiculo",
            "view_venta",
            "add_venta",
        ]
        permisos_consultores = Permission.objects.filter(
            content_type__app_label="vehiculos",
            codename__in=codigos_consultores,
        )
        grupo_consultores.permissions.set(permisos_consultores)

        # 2. Usuarios de prueba
        admin_user, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@concesionaria.ec", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin_user.set_password("Admin1234*")
            admin_user.save()

        gestor_user, created = User.objects.get_or_create(
            username="gestor_admin",
            defaults={"email": "gestor@concesionaria.ec", "first_name": "Carlos", "last_name": "Mendoza"},
        )
        if created:
            gestor_user.set_password("Gestor1234*")
            gestor_user.save()
        gestor_user.groups.set([grupo_admin])

        asesor1, created = User.objects.get_or_create(
            username="asesor_ana",
            defaults={"email": "ana@concesionaria.ec", "first_name": "Ana", "last_name": "Torres"},
        )
        if created:
            asesor1.set_password("Asesor1234*")
            asesor1.save()
        asesor1.groups.set([grupo_consultores])

        asesor2, created = User.objects.get_or_create(
            username="asesor_luis",
            defaults={"email": "luis@concesionaria.ec", "first_name": "Luis", "last_name": "Paredes"},
        )
        if created:
            asesor2.set_password("Asesor1234*")
            asesor2.save()
        asesor2.groups.set([grupo_consultores])

        # 3. Marcas (5 registros)
        marcas_data = [
            ("Toyota", "Japón", "https://www.toyota.com.ec", gestor_user),
            ("Chevrolet", "Estados Unidos", "https://www.chevrolet.com.ec", gestor_user),
            ("Kia", "Corea del Sur", "https://www.kia.com.ec", gestor_user),
            ("Hyundai", "Corea del Sur", "https://www.hyundai.com.ec", gestor_user),
            ("Mazda", "Japón", "https://www.mazda.com.ec", gestor_user),
        ]
        marcas = {}
        for nombre, pais, web, creador in marcas_data:
            obj, _ = Marca.objects.get_or_create(
                nombre=nombre,
                defaults={"pais_origen": pais, "sitio_web": web, "creado_por": creador},
            )
            marcas[nombre] = obj

        # 4. Características (6 registros)
        caract_data = [
            ("Frenos ABS + EBD", Caracteristica.Categoria.SEGURIDAD, "Sistema antibloqueo de frenos con distribución electrónica."),
            ("6 Airbags", Caracteristica.Categoria.SEGURIDAD, "Bolsas de aire frontales, laterales y de cortina."),
            ("Pantalla táctil 10 pulgadas", Caracteristica.Categoria.TECNOLOGIA, "Compatible con Apple CarPlay y Android Auto."),
            ("Cámara de retroceso 360°", Caracteristica.Categoria.TECNOLOGIA, "Sensores de proximidad y visión periférica."),
            ("Climatizador bi-zona", Caracteristica.Categoria.CONFORT, "Control independiente de temperatura para conductor y pasajero."),
            ("Motor Turbo 1.5L", Caracteristica.Categoria.RENDIMIENTO, "Inyección directa de alta eficiencia y bajo consumo."),
        ]
        caracts = {}
        for nombre, cat, desc in caract_data:
            obj, _ = Caracteristica.objects.get_or_create(
                nombre=nombre,
                defaults={"categoria": cat, "descripcion": desc, "creado_por": gestor_user},
            )
            caracts[nombre] = obj

        # 5. Vehículos (6 registros)
        vehiculos_data = [
            ("Toyota", "Corolla Cross", 2025, Decimal("32500.00"), Vehiculo.Estado.VENDIDO, date(2026, 10, 10), asesor1, ["Frenos ABS + EBD", "6 Airbags", "Pantalla táctil 10 pulgadas"]),
            ("Chevrolet", "Tracker Turbo", 2025, Decimal("26900.00"), Vehiculo.Estado.VENDIDO, date(2026, 10, 14), asesor2, ["Motor Turbo 1.5L", "Pantalla táctil 10 pulgadas", "Cámara de retroceso 360°"]),
            ("Kia", "Sportage", 2026, Decimal("34800.00"), Vehiculo.Estado.DISPONIBLE, date(2026, 10, 20), asesor1, ["6 Airbags", "Climatizador bi-zona", "Cámara de retroceso 360°"]),
            ("Hyundai", "Tucson NX4", 2026, Decimal("33900.00"), Vehiculo.Estado.VENDIDO, date(2026, 11, 2), asesor2, ["Frenos ABS + EBD", "Climatizador bi-zona"]),
            ("Mazda", "CX-5 Grand Touring", 2025, Decimal("38500.00"), Vehiculo.Estado.VENDIDO, date(2026, 11, 5), gestor_user, ["6 Airbags", "Climatizador bi-zona", "Cámara de retroceso 360°"]),
            ("Toyota", "Hilux 4x4", 2026, Decimal("45900.00"), Vehiculo.Estado.VENDIDO, date(2026, 11, 12), asesor1, ["Frenos ABS + EBD", "Motor Turbo 1.5L"]),
        ]
        vehiculos = {}
        for m_nombre, modelo, anio, precio, estado, f_ing, creador, c_list in vehiculos_data:
            v_obj, _ = Vehiculo.objects.get_or_create(
                marca=marcas[m_nombre],
                modelo=modelo,
                anio=anio,
                defaults={
                    "precio": precio,
                    "estado": estado,
                    "fecha_ingreso": f_ing,
                    "creado_por": creador,
                },
            )
            v_obj.caracteristicas.set([caracts[c] for c in c_list])
            vehiculos[modelo] = v_obj

        # 6. Ventas (5 registros)
        ventas_data = [
            ("Corolla Cross", "María Fernanda Ruiz", "mf.ruiz@correo.ec", Venta.MetodoPago.CREDITO, date(2026, 11, 1), Decimal("32000.00"), asesor1),
            ("Tracker Turbo", "Diego Armando Salazar", "diego.salazar@correo.ec", Venta.MetodoPago.CONTADO, date(2026, 11, 4), Decimal("26200.00"), asesor2),
            ("Tucson NX4", "Valeria Morales", "valeria.m@correo.ec", Venta.MetodoPago.TRANSFERENCIA, date(2026, 11, 9), Decimal("33500.00"), asesor2),
            ("CX-5 Grand Touring", "Roberto Carlos Vega", "rvega@correo.ec", Venta.MetodoPago.CREDITO, date(2026, 11, 15), Decimal("38000.00"), gestor_user),
            ("Hilux 4x4", "Constructora Andes S.A.", "compras@andes.ec", Venta.MetodoPago.TRANSFERENCIA, date(2026, 11, 18), Decimal("45200.00"), asesor1),
        ]
        for v_modelo, cli_nom, cli_mail, metodo, f_venta, monto, creador in ventas_data:
            Venta.objects.get_or_create(
                vehiculo=vehiculos[v_modelo],
                cliente_email=cli_mail,
                defaults={
                    "cliente_nombre": cli_nom,
                    "metodo_pago": metodo,
                    "fecha_venta": f_venta,
                    "monto_final": monto,
                    "creado_por": creador,
                },
            )

        self.stdout.write(self.style.SUCCESS("Grupos, permisos, usuarios y datos de prueba cargados correctamente."))
