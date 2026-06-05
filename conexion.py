import mysql.connector
# Define una funcion para la conexion
def obtener_conexion():
    # Crea la conexion con la base de datos MySQL
    conexion = mysql.connector.connect(
        # Indica que MySQL esa instalado en la misma computadora
        host = "localhost",
        # Indica el usuario de MySQL
        user = "root",
        # Indica la contraseña del usuario root de MySQL
        password = "admin",
        # Indica el nombre de la base de datos a utilizar
        database = "restaurante_db"
    )
    return conexion
    