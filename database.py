import psycopg2
from psycopg2.extras import RealDictCursor

# Configuración de conexión a PostgreSQL
DB_CONFIG = {
    "host": "localhost",
    "dbname": "escuela_db",
    "user": "postgres",
    "password": "12345678",  
    "port": 5432
}

def get_db_connection():
    try:
        conn = psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        print(f"Error al conectar con la base de datos: {e}")
        return None
