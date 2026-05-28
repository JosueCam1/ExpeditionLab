from sqlmodel import Session, select
from db import engine
from models import Gira, SQLModel

# Datos de todas las giras
giras_data = [
    {
        "slug": "galapagos",
        "semestre": 1,
        "titulo": "GALÁPAGOS",
        "nombre": "Galápagos",
        "descripcion": "Descubre la biodiversidad única de las Islas Encantadas",
        "itinerario": "DÍA 1: Llegada a Galápagos, bienvenida y orientación.\nDÍA 2: Visita a la Estación Científica Charles Darwin.\nDÍA 3: Excursión a la Isla Santa Fe para avistamiento de tortugas.\nDÍA 4: Snorkel en la Bahía Tortuga y observación de iguanas marinas.\nDÍA 5: Visita al Centro de Crianza de Tortugas Gigantes.\nDÍA 6: Actividades académicas.\nDÍA 7: Regreso a Quito.",
        "imagen": "images/galapagos.jpg",
        "precio": 1350,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 650,
        "abono2": 650,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d127940.47325765115!2d-90.375!3d-0.65!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x902d2a8b5f5d5d5d%3A0x5d5d5d5d5d5d5d5d!2sGalapagos%20Islands!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "juyayay",
        "semestre": 2,
        "titulo": "JUYAYAY",
        "nombre": "Juyayay",
        "descripcion": "Aventura en la selva amazónica",
        "itinerario": "DÍA 1: Salida hacia Tena, bienvenida.\nDÍA 2: Visita a comunidades Kichwa.\nDÍA 3: Caminata nocturna por la selva.\nDÍA 4: Visita a cascadas y lagunas.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/juyayay.jpg",
        "precio": 240,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 95,
        "abono2": 95,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-77.987654!3d-0.987654!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sTena!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "kirumaki",
        "semestre": 3,
        "titulo": "KIRUMAKI",
        "nombre": "Kirumaki",
        "descripcion": "Cultura y tradiciones ancestrales",
        "itinerario": "DÍA 1: Viaje a Otavalo.\nDÍA 2: Mercado artesanal y tejidos.\nDÍA 3: Visita a la Laguna de Cuicocha.\nDÍA 4: Talleres de artesanía.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/kirumaki.jpg",
        "precio": 350,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 150,
        "abono2": 150,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-78.267654!3d0.234567!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sOtavalo!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "kiruwayra",
        "semestre": 4,
        "titulo": "KIRUWAYRA",
        "nombre": "Kiruwayra",
        "descripcion": "Aventura en los Andes",
        "itinerario": "DÍA 1: Salida a Baños.\nDÍA 2: Ruta de las cascadas.\nDÍA 3: Puenting y canopy.\nDÍA 4: Visita al Pailón del Diablo.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/kiruwayra.jpg",
        "precio": 550,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 250,
        "abono2": 250,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-78.423456!3d-1.396543!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sBa%C3%B1os!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "sacha",
        "semestre": 5,
        "titulo": "SACHA",
        "nombre": "Sacha",
        "descripcion": "Descubre la selva viva",
        "itinerario": "DÍA 1: Llegada a la selva.\nDÍA 2: Caminata guiada.\nDÍA 3: Visita a lagunas.\nDÍA 4: Observación de flora y fauna.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/sacha.jpg",
        "precio": 340,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 145,
        "abono2": 145,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-75.987654!3d-0.987654!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sAmazon!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "spondylus",
        "semestre": 6,
        "titulo": "SPONDYLUS",
        "nombre": "Spondylus",
        "descripcion": "Costa y tradición costeña",
        "itinerario": "DÍA 1: Llegada a la costa.\nDÍA 2: Visita a playas.\nDÍA 3: Actividades acuáticas.\nDÍA 4: Cultura local y gastronomía.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/spondylus.jpg",
        "precio": 550,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 250,
        "abono2": 250,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-80.987654!3d-1.987654!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sManabi!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    },
    {
        "slug": "yasuni",
        "semestre": 7,
        "titulo": "YASUNÍ",
        "nombre": "Yasuní",
        "descripcion": "Corazón de la Amazonía ecuatoriana",
        "itinerario": "DÍA 1: Llegada al Parque Nacional Yasuní.\nDÍA 2: Navegación por ríos y avistamiento de delfines.\nDÍA 3: Caminata por la selva primaria.\nDÍA 4: Visita a comunidades waorani.\nDÍA 5: Regreso a Quito.",
        "imagen": "images/yasuni.jpg",
        "precio": 680,
        "fecha_abono1": "17 DE MAYO AL 25 DE MAYO",
        "fecha_abono2": "26 DE MAYO AL 16 DE JUNIO",
        "abono_inicial": 50,
        "abono1": 315,
        "abono2": 315,
        "mapa_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15956.345678901234!2d-75.987654!3d-1.087654!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x91d5d5d5d5d5d5d5%3A0x5d5d5d5d5d5d5d5d!2sYasuni%20National%20Park!5e0!3m2!1sen!2sec!4v1700000000000!5m2!1sen!2sec"
    }
]

def seed_database():
    print("📦 Creando tablas...")
    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        # Verificar si ya hay datos
        existing = session.exec(select(Gira)).first()
        if existing:
            print("✅ La base de datos ya tiene datos. No se ejecutó seed.")
            # Mostrar las giras existentes
            giras = session.exec(select(Gira)).all()
            print(f"📋 Giras en BD: {len(giras)}")
            for g in giras:
                print(f"   - {g.slug}: ID={g.id}")
            return
        
        # Insertar todas las giras
        for data in giras_data:
            gira = Gira(**data)
            session.add(gira)
        
        session.commit()
        print(f"✅ Se insertaron {len(giras_data)} giras correctamente")
        
        # Verificar inserción
        giras = session.exec(select(Gira)).all()
        for g in giras:
            print(f"   - {g.slug}: ID={g.id}")

if __name__ == "__main__":
    seed_database()