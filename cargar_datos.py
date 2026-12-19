import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'viajes_project.settings')
django.setup()

from planificador.models import Destino

def cargar_destinos():
    # Los costos están en la MONEDA LOCAL del destino
    destinos = [
        {
            'nombre': 'París',
            'pais': 'Francia',
            'moneda_local': 'EUR',
            'costo_vida_diario': 120.00,   # 120 EUR/día (~$130 USD)
            'descripcion': 'La Ciudad de la Luz, famosa por la Torre Eiffel, el Louvre y su gastronomía.'
        },
        {
            'nombre': 'Tokio',
            'pais': 'Japón',
            'moneda_local': 'JPY',
            'costo_vida_diario': 15000.00, # 15,000 JPY/día (~$100 USD)
            'descripcion': 'Una metrópolis vibrante que combina tradición y tecnología avanzada.'
        },
        {
            'nombre': 'Ciudad de México',
            'pais': 'México',
            'moneda_local': 'MXN',
            'costo_vida_diario': 1000.00,  # 1,000 MXN/día (~$55 USD)
            'descripcion': 'Capital de México, rica en historia, museos y una gastronomía única.'
        },
        {
            'nombre': 'Barcelona',
            'pais': 'España',
            'moneda_local': 'EUR',
            'costo_vida_diario': 100.00,   # 100 EUR/día (~$108 USD)
            'descripcion': 'Ciudad costera con arquitectura modernista, playas y vida nocturna vibrante.'
        },
        {
            'nombre': 'Bangkok',
            'pais': 'Tailandia',
            'moneda_local': 'THB',
            'costo_vida_diario': 1500.00,  # 1,500 THB/día (~$45 USD)
            'descripcion': 'Ciudad exótica con templos impresionantes, mercados flotantes y deliciosa comida callejera.'
        },
        {
            'nombre': 'Roma',
            'pais': 'Italia',
            'moneda_local': 'EUR',
            'costo_vida_diario': 110.00,   # 110 EUR/día (~$119 USD)
            'descripcion': 'La ciudad eterna, hogar del Coliseo, el Vaticano y una de las mejores cocinas del mundo.'
        },
        {
            'nombre': 'Buenos Aires',
            'pais': 'Argentina',
            'moneda_local': 'ARS',
            'costo_vida_diario': 50000.00, # 50,000 ARS/día (~$50 USD)
            'descripcion': 'Capital argentina conocida por su arquitectura europea, el tango y su vida cultural.'
        },
        {
            'nombre': 'Londres',
            'pais': 'Reino Unido',
            'moneda_local': 'GBP',
            'costo_vida_diario': 100.00,   # 100 GBP/día (~$130 USD)
            'descripcion': 'Ciudad global con historia milenaria, museos de clase mundial y una escena cultural diversa.'
        },
        {
            'nombre': 'Dubái',
            'pais': 'Emiratos Árabes Unidos',
            'moneda_local': 'AED',
            'costo_vida_diario': 750.00,   # 750 AED/día (~$200 USD)
            'descripcion': 'Ciudad futurista en el desierto con rascacielos, lujo extremo y atracciones únicas.'
        },
        {
            'nombre': 'Sídney',
            'pais': 'Australia',
            'moneda_local': 'AUD',
            'costo_vida_diario': 200.00,   # 200 AUD/día (~$140 USD)
            'descripcion': 'Ciudad costera famosa por la Ópera de Sídney, sus playas y su estilo de vida relajado.'
        },
    ]

    for data in destinos:
        # Actualiza si ya existe, o crea si no existe
        destino, created = Destino.objects.update_or_create(
            nombre=data['nombre'],
            defaults=data
        )
        if created:
            print(f"✅ Destino creado: {destino.nombre} ({destino.costo_vida_diario} {destino.moneda_local}/día)")
        else:
            print(f"🔄 Destino actualizado: {destino.nombre} ({destino.costo_vida_diario} {destino.moneda_local}/día)")

if __name__ == '__main__':
    print("🚀 Cargando/actualizando destinos turísticos...")
    cargar_destinos()
    print("✅ ¡Carga completada!")