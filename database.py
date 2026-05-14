import psycopg2
from psycopg2 import Error

def obtener_conexion():
    """Establece conexión forzando idioma inglés para evitar errores de tildes en Windows."""
    try:
        conexion = psycopg2.connect(
            user="postgres",
            password="12345",  # <--- COLOCA AQUÍ LA CLAVE QUE PUSISTE EN PGADMIN
            host="127.0.0.1",
            port="5432",
            database="gestion_contratos",
            options="-c lc_messages=C" 
        )
        return conexion
    except Exception as e:
        print("\n" + "="*45)
        print("ESTADO DE LA CONEXIÓN:")
        # Limpiamos el mensaje por si acaso queda algún rastro de caracteres raros
        error_msg = str(e).encode('ascii', 'ignore').decode('ascii')
        print(f"MENSAJE DEL SERVIDOR: {error_msg}")
        
        print("\nSI EL MENSAJE DICE 'password authentication failed':")
        print("1. La contraseña en este código NO coincide con la de pgAdmin.")
        print("2. Revisa que el usuario sea 'postgres'.")
        print("="*45 + "\n")
        return None

def inicializar_db():
    """Crea la estructura de tablas en PostgreSQL."""
    conexion = obtener_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            
            # Creación de tabla de Usuarios
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id SERIAL PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL
                );
            ''')
            
            # Creación de tabla de Contratos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS contratos (
                    id SERIAL PRIMARY KEY,
                    proveedor VARCHAR(100) NOT NULL,
                    descripcion TEXT,
                    fecha_inicio DATE NOT NULL,
                    fecha_vencimiento DATE NOT NULL,
                    monto DECIMAL(12, 2),
                    usuario_id INTEGER REFERENCES usuarios(id) ON DELETE CASCADE
                );
            ''')
            
            conexion.commit()
            print(">>> [LOGRADO] Base de datos sincronizada y tablas creadas.")
            
        except Exception as e:
            print(f"Error al crear las tablas: {e}")
        finally:
            if 'cursor' in locals(): 
                cursor.close()
            conexion.close()
    else:
        print(">>> Fallo de inicio: El sistema no pudo conectar con PostgreSQL.")

if __name__ == "__main__":
    inicializar_db()