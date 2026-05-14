import hashlib
from database import obtener_conexion

def generar_hash(password):
    """Encripta la contraseña usando el algoritmo SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def registrar_usuario(username, password):
    """Registra un nuevo usuario en la base de datos PostgreSQL."""
    conexion = obtener_conexion()
    if not conexion:
        return False
    
    try:
        cursor = conexion.cursor()
        password_enc = generar_hash(password)
        
        cursor.execute(
            "INSERT INTO usuarios (username, password) VALUES (%s, %s)", 
            (username, password_enc)
        )
        
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al registrar usuario: {e}")
        return False
    finally:
        if 'cursor' in locals(): cursor.close()
        conexion.close()

def verificar_login(username, password):
    """
    Valida las credenciales y devuelve los datos del usuario.
    Retorna (id, username) si es correcto, o None si falla.
    """
    conexion = obtener_conexion()
    if not conexion:
        return None
    
    try:
        cursor = conexion.cursor()
        password_enc = generar_hash(password)
        
        # CAMBIO CLAVE: Ahora seleccionamos el ID y el USERNAME
        cursor.execute(
            "SELECT id, username FROM usuarios WHERE username = %s AND password = %s", 
            (username, password_enc)
        )
        
        resultado = cursor.fetchone()
        
        # Retorna la tupla (id, nombre) o None si no existe
        return resultado 
        
    except Exception as e:
        print(f"Error al verificar login: {e}")
        return None
    finally:
        if 'cursor' in locals(): cursor.close()
        conexion.close()